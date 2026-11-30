"""Region 5 data on the company 2027 budget basis (Nov 30).

Takes the company 2027 forecast data (../2027-fleet-forecast/data/data.json) and rebuilds the Region 5 baseline as it stands
before 355CD is disbanded: units the company file moves out of 355CD on Jan 1, 2027 are put back at 355CD here, so the
disband can be shown as the scenario. Keeps Region 5's own delivery, utilization and propane inputs from the Nov 4 data.
Company basis carried over: Nov 18 roster, 2027 fixed + variable flat rates (per mile / per hour, with the service-reading
hour corrections), new-unit maintenance backfill, actual fuel-card gallons, registration & inspections without ad valorem.
Not carried over: the company budget adjustment lines (accounting revision) and the 2027 replacement plan."""
import json, re, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
CO = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(ROOT), '2027-fleet-forecast', 'data', 'data.json')
c = json.load(open(CO)); old = json.load(open(os.path.join(ROOT, 'inputs', 'region5_inputs.json')))   # Region 5 deliveries, utilization, propane, seasonality (Nov 4)
R5 = ['355CD', '355', '015', '033', '037', '041', '088', '089', '093', '097', '100', '103', '108']
SOLD_355CD = {r['id'] for r in c['repl'] if r.get('sellOnly') and '355CD disbanded' in r.get('status', '')}
mv = re.compile(r'Moves (\S+) to (\S+) on Jan 1, 2027')
out_assets = []
for a in c['assets']:
    if a['status'] == 'Budget adjustment': continue
    loc = a['loc']; flags = list(a.get('flags') or [])
    for f in flags:
        m = mv.search(f)
        if m: loc = m.group(1)
    if a['status'] == 'Book only' and any('355 Centralized' in f for f in flags): loc = '355CD'
    if a['id'] in SOLD_355CD: loc = '355CD'
    if loc not in R5: continue
    flags = [f for f in flags if not mv.search(f)]
    cls = a['cls'] if a['cls'] in ('Truck', 'Forklift', 'TMFL', 'Trailer') else 'Trailer'   # equipment / book-only: no miles, fuel or propane
    reg = round((a.get('reg') or 0) - (a.get('adv') or 0), 4)                              # ad valorem is not a fleet expense
    out_assets.append(dict(id=a['id'], loc=loc, type=a['type'], cls=cls, make=a.get('make'), own=a['own'], status=a['status'], isd=a['isd'], term=a['term'],
        dep=a['dep'], depElig=a['depElig'], depSrc=a.get('depSrc', ''), lease=a['lease'], flat=c['flat'].get(a['type']),
        maint=round((a.get('maint') or 0) + (a.get('tire') or 0), 2), miles=a.get('miles') or 0, gal=a.get('gal') or 0, gpm=a.get('gpm') or 0,
        lp=a.get('lp') or 0, galW=a.get('galW'), reg=reg, tel=a.get('tel') or 0, hrs=a.get('hrs'), flags=flags))
data = dict(old)
data.update(generated='2026-11-30 (company 2027 budget basis)', assets=out_assets, flat=c['flat'], varRate=c['varRate'], varPer=c['varPer'], varAvg=c['varAvg'],
            fuelRate=c['fuelRate'], lpRate=c['lpRate'], ratesVer='r5-2027-basis-2026-11-30')
data.pop('mileRate', None)
json.dump(data, open(os.path.join(ROOT, 'data', 'data.json'), 'w'), separators=(',', ':'))
import collections
print(len(out_assets), dict(collections.Counter(a['loc'] for a in out_assets)))
