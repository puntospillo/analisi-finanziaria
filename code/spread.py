"""Spread BTP-Bund a 10 anni, serie lunga per la pagina (punti base).
2016-2019: medie mensili OECD via FRED; dal 2020: chiusure giornaliere di spread_storico.csv (export Investing.com);
dopo l'ultima data del file: chiusure di Teleborsa raccolte a ogni aggiornamento."""
import csv, os

def serie(mensile_it, mensile_de, recente):
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'spread_storico.csv')) as f:
        day = {r['data']: round((float(r['btp10']) - float(r['bund10'])) * 100, 1) for r in csv.DictReader(f)}
    fine, inizio = max(day), min(day)
    pts = {d[:8] + '15': round((mensile_it[d] - mensile_de[d]) * 100) for d in set(mensile_it) & set(mensile_de) if '2016-10-01' <= d < inizio}
    pts.update(day)
    pts.update({d: v for d, v in zip((recente or {}).get('d', []), (recente or {}).get('v', [])) if d > fine})
    ds = sorted(pts)
    return {'d': ds, 'v': [pts[d] for d in ds], 'giornaliero_dal': inizio, 'fonte': 'OECD via FRED (mensile, fino al 2019); Investing.com (giornaliero, dal 2020); Teleborsa / Borsa Italiana (ultime sedute)'}
