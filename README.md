# 355CD / Region 5 Fleet Forecast 2027

Interactive dashboard that forecasts 2027 fleet costs for McCoy's Region 5 (355CD Pharr Central Delivery, 355 Pharr Reload and 11 stores) and compares the current delivery model with scenarios that reassign, terminate or relocate assets.

Open `index.html` in a browser (or the GitHub Pages site). Scenario changes are kept in the viewer's browser only.

**Saving and sharing a scenario:** use **Export to Excel** to download a workbook (Summary, Changes, Volume overrides, Assets, Monthly, Truck utilization, Forklift utilization, Inputs). Use **Import scenario** on the Reassign assets tab to load that workbook back; the changes, delivery overrides and inputs are restored. The Excel library loads from cdnjs, so exporting needs an internet connection.

## What it shows
- Baseline vs. scenario 2027 costs by month, location, asset and cost category.
- Two views: **location charges** (355CD/355: fuel, maintenance, depreciation, lease; stores: fuel, flat rate, $0.425 per truck mile) and **Region 5 operating cost** (what the company actually spends).
- Asset reassignment between locations, Terminate (sell / return lease) and Relocate out of Region 5, each with an effective month.
- Delivery-truck utilization (deliveries, miles, cost per delivery, time-away utilization) and forklift utilization (hours per day vs. the company average, yard tickets).
- Editable assumptions: 2027 fuel and propane rates, flat rates, mileage rate, mileage and maintenance trends, deliveries per moved truck.

## Files
- `index.html` — the built dashboard.
- `data/data.json` — asset-level model inputs and store metrics built from the source exports.
- `src/build_data.py` — builds `data.json` from the source exports (asset roster, depreciation, leases, maintenance, WEX fuel, propane, Geotab miles, store metrics, yard tickets). The source exports are not in this repo.
- `src/load_miles.py` — combines the monthly Geotab mileage files.
- `src/template.html` — dashboard source; `src/build_html.py` injects the data and logo to produce `index.html`.

Assumptions and method are documented on the dashboard's **Assumptions & data** tab.

## Company 2027 basis + final 355CD plan (Nov 30)

- **Data** now comes from the company 2027 forecast (`src/build_from_company.py`, reading `../2027-fleet-forecast/data/data.json`): Nov 18 roster, 2027 fixed + variable flat rates (per mile / per hour with the service-reading hour corrections), new-unit maintenance backfill, actual fuel-card gallons, registration & inspections without ad valorem. Region 5's delivery, utilization, propane and seasonality inputs are kept in `inputs/region5_inputs.json`. Not included: the company budget adjustment lines and the 2027 replacement plan.
- **Final 355CD plan (locked)** from `inputs/355CD_disband_2027.xlsx` is the default scenario: 23 moves within Region 5, 3 relocated out (242013, 599029, 626005), 5 terminated (380041, 380043, 747083, 14214, and 379007 replaced by 382058), and 355CD depreciation-only lines to 355.
- **Moved trucks carry their own miles and fuel** (new default, per Julian): the earlier returned-deliveries mileage method is still available as a toggle on the Assumptions tab.
- Result: location charges $2,583,448 baseline → $2,528,603 (−$55K); 355CD + 355 −$523K, stores +$468K. Region 5 operating cost −$129K (removals −$103K: terminated $73K company saving, relocated out $30K).
