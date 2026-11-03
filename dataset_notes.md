# Real Retail Dataset Notes

## Source
UCI Online Retail, contributed by Daqing Chen.
https://archive.ics.uci.edu/dataset/352/online+retail
License: CC BY 4.0.

## Initial inspection
- 541,909 rows, and 8 columns.
- Invoice dates span December 1, 2010 to December 9, 2011.
- 1,454 missing descriptions and 135,000 missing customer IDs.
- 10,624 negative-quanity rows; no zero-quantity rows.
- 2,517 rows with nonpositive prices.
- These categories can overlap

## Observations
The inspected negative-quantity examples have cancellation invoice prefixes.
One example is a discount adjustment rather than physical merchandise.
The inspected zero-price examples lack descriptions and customer IDs;
their purpose remains uncertain.

## Proposed baseline selection
Use positive-quantity, positive-price, non-cancellation records for
a small set of confirmed merchandise products. Preserve exclusion counts.
Do not require customer IDs for product-level analysis.

## limitations
Recorded sales do not reveal unmet demand or historical stock availability.
The final date may be incomplete.
Purchase costs, starting inventory, and delivery times require explicit
scenario assumptions. Selling prices are not purchasing costs.

