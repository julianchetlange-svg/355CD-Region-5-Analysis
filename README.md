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
- **Final 355CD plan (locked)** from `inputs/355CD_disband_2027.xlsx` is the default scenario: 22 moves from 355CD within Region 5 (plus 699020 from 037 to 100), 3 relocated out (242013, 599029, 626005), 5 terminated (380041, 380043, 747083, 14214, and 379007 replaced by 382058), and 355CD depreciation-only lines to 355.
- **Moved trucks carry their own miles and fuel** (new default, per Julian): the earlier returned-deliveries mileage method is still available as a toggle on the Assumptions tab.
- Result: location charges $2,583,448 baseline → $2,528,603 (−$55K); 355CD + 355 −$523K, stores +$468K. Region 5 operating cost −$129K (removals −$103K: terminated $73K company saving, relocated out $30K).

### Final 355CD plan: every unit (effective January 1, 2027)

| Unit | Type | From | To | Treatment |
|---|---|---|---|---|
| 247025 | Truck Mounted Forklift | 355CD | 015 Harlingen | Move (flat rate) |
| 482012 | Flatbed Trailer | 355CD | 015 Harlingen | Move (flat rate) |
| 751014 | Tractor TA | 355CD | 015 Harlingen | Move (flat rate) |
| 13064 | Flatbed Trailer | 355CD | 033 Pharr | Move (flat rate) |
| 244020 | Truck Mounted Forklift | 355CD | 033 Pharr | Move (flat rate) |
| 386038 | 6K Yard Forklift | 355CD | 033 Pharr | Move (flat rate) |
| 749002 | Tractor TA | 355CD | 033 Pharr | Move (flat rate) |
| 241044 | Truck Mounted Forklift | 355CD | 037 Brownsville | Move (flat rate) |
| 758011 | 24' TA Flatbed | 355CD | 037 Brownsville | Move (flat rate) |
| 242012 | Truck Mounted Forklift | 355CD | 041 Laredo | Move (flat rate) |
| 484004 | Flatbed Trailer | 355CD | 041 Laredo | Move (flat rate) |
| 749007 | Tractor TA | 355CD | 041 Laredo | Move (flat rate) |
| 697033 | 20' Slide Flatbed | 355CD | 089 Mission | Move (flat rate) |
| 243029 | Truck Mounted Forklift | 355CD | 093 Weslaco | Move (flat rate) |
| 758005 | 24' TA Flatbed | 355CD | 093 Weslaco | Move (flat rate) |
| 383052 | 6K Yard Forklift | 355CD | 093 Weslaco | Move (flat rate) |
| 699020 | 20' Slide Flatbed | 037 Brownsville | 100 Edinburg | Move (flat rate) |
| 382058 | 6K Yard Forklift | 355CD | 108 Rio Grande City | Move (flat rate); replaces 379007 |
| 384041 | 8K Yard Forklift | 355CD | 355 Pharr Reload | Move (P&L, actual cost) |
| 384100 | 8K Boxcar Forklift | 355CD | 355 Pharr Reload | Move (P&L, actual cost) |
| 599031 | Pickup | 355CD | 355 Pharr Reload | Move (P&L, actual cost) |
| 747104 | 24' Conveyor (leased, holding rental) | 355CD | 355 Pharr Reload | Move (P&L, actual cost) |
| 750012 | 16' Conveyor | 355CD | 355 Pharr Reload | Move (P&L, actual cost) |
| 242013 | Truck Mounted Forklift | 355CD | Pool 764 (Region 4) | Relocated out of Region 5; replaces 241011 |
| 599029 | Pickup | 355CD | 450 Millwork | Relocated out of Region 5; replaces 599007 |
| 626005 | 20' Slide Flatbed | 355CD | 043 Huntsville | Relocated out of Region 5; replaces 694010 |
| 380041 | 6K Yard Forklift (leased) | 355CD | — | Terminated: lease returned |
| 380043 | 6K Yard Forklift (leased) | 355CD | — | Terminated: lease returned |
| 747083 | Tractor TA | 355CD | — | Terminated: sold Jan 2027 (its ordered replacement goes to 752003 at 353) |
| 14214 | Flatbed Trailer | 355CD | — | Terminated: sold Jan 2027 |
| 379007 | 6K Yard Forklift | 108 Rio Grande City | — | Terminated: sold Jan 2027, replaced by 382058 |
| BA-049675 / BA-049777 | 755026 (risk hold) depreciation | 355CD | 355 Pharr Reload | Depreciation only |
| BAL-045506 | Depreciation-only line | 355CD | 355 Pharr Reload | Depreciation only |

All 29 units at 355CD are accounted for: 22 move within Region 5, 3 relocate out and 4 are terminated. 699020 (037 to 100) and 379007 (sold at 108) are also part of the plan. The source sheet is `inputs/355CD_disband_2027.xlsx`.
