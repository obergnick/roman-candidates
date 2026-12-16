#!/usr/bin/env python3
"""Refit the straight-line motion from positions.csv."""
import csv, math, os
r = list(csv.DictReader(open(os.path.join(os.path.dirname(__file__), "positions.csv"))))
t = [(float(x["mjd_utc"]) - float(r[0]["mjd_utc"])) * 24 for x in r]
dec = [float(x["dec_deg"]) for x in r]
c = math.cos(math.radians(sum(dec) / len(dec)))
x = [float(v["ra_deg"]) * c * 3600 for v in r]
y = [d * 3600 for d in dec]
w = [1 / float(v["sigma_arcsec"]) ** 2 for v in r]

def fit(v):
    mt = sum(a * b for a, b in zip(w, t)) / sum(w)
    mv = sum(a * b for a, b in zip(w, v)) / sum(w)
    k = sum(a * (b - mt) * (d - mv) for a, b, d in zip(w, t, v)) / sum(a * (b - mt) ** 2 for a, b in zip(w, t))
    return k, [d - mv - k * (b - mt) for b, d in zip(t, v)]

(kx, ex), (ky, ey) = fit(x), fit(y)
rms = math.sqrt(sum(a * a + b * b for a, b in zip(ex, ey)) / len(r))
print(f'rate {math.hypot(kx, ky):.2f} "/h  PA {math.degrees(math.atan2(kx, ky)) % 360:.1f} deg  '
      f'arc {t[-1]:.2f} h  rms {rms:.3f} "')
