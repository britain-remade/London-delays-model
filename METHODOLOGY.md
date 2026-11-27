# London's Delay Tax: method

Britain Remade, November 2026.

The calculator shows, for each London borough, how likely a small housing scheme is to get a late planning decision, how late it typically is, and what that delay costs a small builder in extra borrowing. We call that cost the Delay Tax.

## The Delay Tax

The Delay Tax is the extra interest a small builder pays on a bridging loan while waiting for a late planning decision on a site it has already bought:

> plot price × share borrowed (50%) × interest rate (15% a year) ÷ 12 × months past the statutory deadline

* **Average delay:** the borough's typical late decision, meaning the median time past the deadline among approved applications that were decided late.
* **Most delayed:** the borough's slowest tenth of decisions, meaning the 90th-percentile decision time, less the deadline.

Each figure is shown in total, per home and per m² of new floorspace.

## The planning data

Source: [Serac Technologies](https://seractech.co.uk). Britain Remade analysed 15,980 London planning decisions on schemes of 1–25 homes. The calculator uses the 7,953 that approved new homes, timed from validation to decision. It leaves out refused applications, which are decided faster and never go ahead, change-of-use applications, and the City of London.

| Scheme size | Statutory deadline | Decisions used | Period |
|---|---|---|---|
| 1 home; 2–9 homes | 8 weeks | 6,996 | decided July 2024 to October 2026 |
| 10–25 homes (major applications) | 13 weeks | 957 | decided January 2018 to October 2026 |

Across London, 62% of approved 1–9-home schemes were decided late.

Notes on the data:

* **10–25 homes.** Recent decisions alone are too few for borough figures (about five per borough since July 2024), so the full period is used. London-wide, overruns have lengthened, from a median of 33 weeks over 2018–2026 to 42 weeks since July 2024. The 10–25-home figures probably understate current delays.
* **Small samples.** The number of decisions behind each borough figure is shown on the page; some are small.
* **Longest waits** are shown as recorded. The longest, about 8.5 years, is probably an application that stalled for years before being decided.

## The plot price

The plot price comes from 22 real London sales and listings of comparable sites, mostly 2025–26 auction results. The sales are in `data/land-sales-evidence.csv`.

| Site type | Sales used | Priced |
|---|---|---|
| Garden plots (no planning permission) | 3 | per m² of site |
| Shops | 3 | per m² of site |
| Lock-up garages | 8 | per m² of site |
| Bungalows | 5 | per property |
| Detached houses | 3 | per property |

**Matching sales to boroughs.** Each sale is matched to every borough by the market that sets its price:

* **Garage courts and garden plots** sell on their development potential. They follow MHCLG's [Land value estimates for policy appraisal 2023](https://www.gov.uk/government/publications/land-value-estimates-for-policy-appraisal-2023), converted to land value per home. Those land values rise about 1.7 times as fast as house prices across London.
* **Bungalows, detached houses and shops** sell on their existing use. They follow the UK House Price Index average for all homes (August 2026).

**The estimate.** The median sale gives the central estimate, and the lowest and highest give the range. Users can type their own plot price instead.

**What planning permission is worth.** Three plots sold with planning permission are listed for comparison only. They fetched £438–£2,182 per m², against £115–£142 for plots without permission.

**Plot sizes:**

| Project | Homes (typical; range) | Model plot | Scaling |
|---|---|---|---|
| End-of-terrace houses | 1; 1–3 | 150 m² side garden per home | grows with homes |
| Flats over a shop | 4; 2–25 | 216 m² (two 6 m × 18 m units) | grows with homes |
| Garage-court flats | 6; 2–21 | 700 m² (about 15 garages, 47 m² each) | grows with homes |
| Bungalow replacement | 6; 4–9 | one bungalow on 675 m² | fixed: more homes means building more densely |
| Corner-plot houses | 5; 3–7 | one detached house on 700 m² | fixed: more homes means building more densely |

The caps keep every site within the Small Site Design Code's 0.25-hectare limit, and within its rule that new development covers no more than twice the old footprint.

## The borrowing

Small builders typically fund a site with their own capital plus a bridging loan. The calculator assumes half the plot price is borrowed at 15% a year, in line with lenders' rates for land without planning permission of roughly 0.85–2% a month. Interest is counted at a flat monthly rate.

The Delay Tax is a minimum. It leaves out:

* the cost of the builder's own capital
* loan extension fees
* extra consultants' fees
* the costs of holding the site

## Limitations

* **Agreed extensions.** The data does not record agreed extensions of time, so every decision after the deadline counts as late.
* **Other stages.** It does not cover pre-application or validation time, or withdrawn and undecided applications.
* **Outer-London evidence.** The land evidence is mostly from outer London, and auction prices tend to sit below private sales.
* **Guide prices.** Guide and asking prices are not sale prices.
* **Large garage courts.** These probably cost less per m² than small ones, but there are too few completed block sales to measure the difference, so the calculator doesn't apply one.

## Sources

* [Serac Technologies](https://seractech.co.uk): planning decision data.
* Greater London Authority, *London Small Site Design Code*, consultation draft, September 2026.
* MHCLG, [Land value estimates for policy appraisal 2023](https://www.gov.uk/government/publications/land-value-estimates-for-policy-appraisal-2023) (published March 2026).
* HM Land Registry, UK House Price Index, August 2026, via [GREM Capital](https://home.grem.capital/en/prices/united-kingdom/london).
* MHCLG, [Technical housing standards: nationally described space standard](https://www.gov.uk/government/publications/technical-housing-standards-nationally-described-space-standard).
* Land sales:
  * Auction House London results, December 2025 to May 2026
  * Strettons
  * UK Auction List
  * Rightmove auction listings
  * Village Estates

  Links for each sale are in `data/land-sales-evidence.csv`.
* Bridging finance: MT Finance Bridging Trends Q3 2026, via [Mortgage Solutions](https://www.mortgagesolutions.co.uk/specialist-lending/bridging/2026/11/10/bridging-lending-rises-as-landlords-target-investment-purchases/); [Finbri](https://www.finbri.co.uk/bridging-loan/land).
