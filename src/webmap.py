"""Build a web page that maps current tropical disturbances and scores them with the locked global specification.

usage: webmap.py [YYYY-MM-DDTHH]      (default: latest final ERA5 step in the ARCO store)  ->  outputs/global/hotspots.html

For one ERA5 time it finds open-ocean 850-hPa cyclonic-vorticity maxima (same detector and rules as the catalogue), cuts the
15-degree box around each, computes the 17 locked predictors and applies the locked weights: probability of reaching tropical-storm
strength within about 48 h and 72 h, probability of Cat 3+ if it does, and expected lifetime peak wind.  Read the intensity
columns with the test results in mind: they carry little or no validated skill.
"""
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
import disturbances as D
import era5io
import extract_cutouts as X
import features as ft
import geo
import gl_extract as gx
import gl_features as gf
import gl_final as G
import gl_regions as R

ROOT = Path(__file__).resolve().parents[1]
ROW0, ROW1, PAD = 240, 481, 40          # 30N..30S, with 10 degrees of longitude wrapped on each side


def candidates(ts, thr):
    rd = lambda v, lev=None: era5io.read_rows(v, ts, ROW0, ROW1, lev)
    u, v, sst = rd("u_component_of_wind", [850])[0], rd("v_component_of_wind", [850])[0], rd("sea_surface_temperature")
    wrap = lambda a: np.concatenate([a[:, -PAD:], a, a[:, :PAD]], axis=1)
    lat = 90.0 - 0.25 * np.arange(ROW0, ROW1)
    lon = 0.25 * (np.arange(-PAD, era5io.NLON + PAD))
    zs = D.smooth(np.sign(lat)[:, None] * D.vorticity(wrap(u), wrap(v), lat))
    d = D.detect(zs, D.smooth_nan(wrap(sst)), thr, lat, lon)
    d = d[(d.lon >= 0) & (d.lon < 360)].copy()
    d["lon"] = ((d.lon + 180) % 360) - 180
    ok = (d.lat.abs().between(5, 20) & (d.sst > 299.15) & (geo.dist2land_ne_km(d.lat.values, d.lon.values, 1400.0) >= 300)
          & (geo.dist2land_km(d.lat.values, d.lon.values) >= 300))
    return d[ok].reset_index(drop=True)


def basin(lat, lon):
    b = R.basin_of(lat, lon)
    west = (np.asarray(lon) < 0) & (np.asarray(lat) > 0)
    return np.where(west, geo.basin_of(lat, lon), b)


def score(ts, d, spec):
    with ThreadPoolExecutor(16) as ex:
        cut = list(ex.map(lambda r: X.cutout(r[0], r[1], ts), zip(d.lat, d.lon)))
    A = np.stack([np.stack([c, c]) for c in cut])                     # same box in both lead slots
    C = {c: i for i, c in enumerate(X.CHANNELS)}
    trop = pd.Series({ts: gx.tropical_sst(ts)})
    out = d.copy()
    out["basin"] = basin(d.lat.values, d.lon.values)
    for lead in (48, 72):
        idx = pd.DataFrame({"t_ref": ts + pd.Timedelta(hours=lead), f"has_m{lead}": True, f"centre_lat_m{lead}": np.round(d.lat * 4) / 4,
                            f"centre_lon_m{lead}": np.round(d.lon * 4) / 4})
        f = pd.concat([ft.lead_features(A, idx, C, lead), gf.extras(A, idx, C, lead, trop)], axis=1)
        for k in gf.VORT:
            f[f"{k}_m{lead}"] *= np.sign(d.lat.values)
        f = f.add_prefix("P_").assign(basin=out.basin.values)
        for task, kind in (("genesis", "clf"), ("cat3", "clf"), ("peak_wind", "reg")):
            L = spec["models"][f"{task}|{lead}"]
            z = G.linear_score(L, f, lead) + f.basin.map(L["basin_offset"]).fillna(0.0).values     # other basins: universal weights only
            out[f"{task}_{lead}"] = G.sig(z) if kind == "clf" else z
        if lead == 48:
            for k in ("sst_rel", "rhmid", "shear_deep", "zeta850_in"):
                out[k] = f[f"P_{k}_m48"].values
    return out


PAGE = """<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Tropical cyclone formation hotspots</title>
<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css"><script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
<style>body{font-family:system-ui,sans-serif;margin:0;color:#0b0b0b;background:#fcfcfb}header{padding:12px 18px}h1{font-size:18px;margin:0 0 4px}
p{margin:2px 0;color:#52514e;font-size:13px}#map{height:56vh}table{border-collapse:collapse;font-size:13px;margin:10px 18px;font-variant-numeric:tabular-nums}
th,td{padding:4px 10px;border-bottom:1px solid #e1e0d9;text-align:right}th:first-child,td:first-child{text-align:left}.legend{background:#fcfcfb;padding:6px 8px;font-size:12px;line-height:1.5}
.sw{display:inline-block;width:12px;height:12px;border-radius:6px;margin-right:5px;vertical-align:-1px}</style></head><body>
<header><h1>Open-ocean disturbances and their chance of becoming a tropical cyclone</h1>
<p>ERA5 analysis time __TIME__ UTC · __N__ disturbances · locked five-basin specification (fitted 2005–2015). Systems that are already tropical cyclones are not removed and appear with probabilities near 100%. Marker colour: probability of reaching
34 kt within about 48 h. Peak wind and Cat 3+ columns are shown for completeness; see the test report for how little skill they carry.</p></header>
<div id="map"></div><table id="tab"></table>
<script>
const data = __DATA__;
const col = p => p >= 0.8 ? '#0d366b' : p >= 0.6 ? '#1c5cab' : p >= 0.4 ? '#3987e5' : p >= 0.2 ? '#86b6ef' : '#cde2fb';
const map = L.map('map', {worldCopyJump: true}).setView([8, -150], 2);
L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {attribution: '&copy; OpenStreetMap contributors', maxZoom: 7}).addTo(map);
const pct = x => (100 * x).toFixed(0) + '%';
data.forEach(d => L.circleMarker([d.lat, d.lon], {radius: 6 + 10 * d.genesis_48, color: '#fcfcfb', weight: 2, fillColor: col(d.genesis_48), fillOpacity: 0.95})
  .bindPopup(`<b>${d.basin}</b> ${d.lat.toFixed(1)}°, ${d.lon.toFixed(1)}°<br>Genesis within 48 h: ${pct(d.genesis_48)}<br>within 72 h: ${pct(d.genesis_72)}
  <br>Cat 3+ if it forms: ${pct(d.cat3_48)}<br>Expected peak wind: ${d.peak_wind_48.toFixed(0)} kt`).addTo(map));
const lg = L.control({position: 'bottomleft'});
lg.onAdd = () => { const e = L.DomUtil.create('div', 'legend'); e.innerHTML = '<b>Genesis within 48 h</b><br>' +
  [[0.8, '≥ 80%'], [0.6, '60–80%'], [0.4, '40–60%'], [0.2, '20–40%'], [0, '< 20%']].map(([p, t]) => `<span class="sw" style="background:${col(p)}"></span>${t}`).join('<br>'); return e; };
lg.addTo(map);
const cols = [['basin', 'Basin'], ['lat', 'Lat'], ['lon', 'Lon'], ['genesis_48', 'Genesis 48 h'], ['genesis_72', 'Genesis 72 h'], ['cat3_48', 'Cat 3+ if formed'],
  ['peak_wind_48', 'Expected peak (kt)'], ['sst_rel', 'Relative SST (K)'], ['rhmid', 'RH 700–500 (%)'], ['shear_deep', 'Shear (m/s)'], ['zeta850_in', 'Vorticity (1e-5/s)']];
const fmt = (k, v) => k === 'basin' ? v : k.startsWith('genesis') || k.startsWith('cat3') ? pct(v) : v.toFixed(1);
document.getElementById('tab').innerHTML = '<tr>' + cols.map(c => `<th>${c[1]}</th>`).join('') + '</tr>' +
  data.map(d => '<tr>' + cols.map(c => `<td>${fmt(c[0], d[c[0]])}</td>`).join('') + '</tr>').join('');
</script></body></html>"""

if __name__ == "__main__":
    ts = pd.Timestamp(sys.argv[1]) if len(sys.argv) > 1 else era5io.VALID_STOP.floor("12h")
    spec = json.load(open(G.SPEC))
    thr = float(pd.read_parquet(ROOT / "data/interim/detections.parquet").zeta_thr.iloc[0])
    d = score(ts, candidates(ts, thr), spec).sort_values("genesis_48", ascending=False)
    names = dict(R.BASIN_NAME, other="Other basin (universal weights)")
    d["basin"] = d.basin.map(names).fillna("Other basin (universal weights)")
    keep = ["basin", "lat", "lon", "genesis_48", "genesis_72", "cat3_48", "peak_wind_48", "sst_rel", "rhmid", "shear_deep", "zeta850_in"]
    html = PAGE.replace("__TIME__", f"{ts:%Y-%m-%d %H:%M}").replace("__N__", str(len(d))).replace("__DATA__", json.dumps(json.loads(d[keep].round(3).to_json(orient="records"))))
    (G.OUT / "hotspots.html").write_text(html, encoding="utf-8")
    print(f"{G.OUT / 'hotspots.html'}: {len(d)} disturbances at {ts}")
    print(d[keep[:7]].round(2).head(8).to_string(index=False))
