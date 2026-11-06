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

## Learning and Evaluation periods
Learning: January 1-June 30, 2011.
Evaluation: July 1-31, 2011.

Learning-period selection removed, in order:
- 3,766 cancellation rows.
- 688 additional nonpositive-quanity rows.
- 517 additional nonpositive-price rows.
- 198,451 candidate positive-sales rows remaining.

## Cancellation finding
Product 23166 has a positive entry of 74,215 units followed
16 minutes later by an exact negative reversal for the same customer.
Removing cancellation rows alone retained the original positive entry
and inflated this products's apparent sales.

Exclude product 23166 from the initial baseline.
Remaining positive records are not guaranteed fulfilled demand.

Products 85099B and 85123A are provisional candidates.
They still require inspection for concentrated purchases and reversals.

## Initial inventory simulation

Product: 85099B, Jumbo Bag Red Retrospot.
Targets use January-June average daily recorded positive sales.
July is now a development period because we compare policies using it.

Assumptions:
- Starting stock is 300 units.
- Orders restore stock toward the target every morning
- Orders arrive immediately, before daily demand.
- There are no purchasing-budget or supplier-capacity constraints.
- Unfulfilled demand is lost rather than carried forward.
- Recorded positive sales are used as a demand proxy.
- Dates without qualifying records contribute zero recorded sales.

Compared coverage settings: 1, 2, and 7 days.
Larger targets reduced shortages but increased average closing stock.
No best policy is established without service requirements or cost assumptions.

