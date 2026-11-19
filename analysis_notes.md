## Practice Sales Analysis

## Data and scope

synthetic sales summaries and number crunching
for three products over three days. Using complete datasets 
and a separate noisy and messy one.


## Findings

Pencil leads with 24 units, while Notebooks lead in revenue with
40$. Total revenue is 87$ according to data. Daily revenue is 31$,
31$, and 25$ respectively.


## Cleaning decisions

Standardized product names, removed a confirmed accidental
duplicate, and separated the record with missing quantity for
review.


## Limitations

The messy dataset supports 85$ in revenue from known quantities,
but the full revenue total remains unknown because one sales quantity is missing.
Three synthetic-data days don't establish a reliable trend,
the revenue measures sales income; profit requires accounting for costs.

## Budget-constrainted purchasing experiment

Compared two policies using identical three-day synthetic demand,
starting stocks, targets, costs, and a 12$ budget that resets daily.
Deliveries arrive immediately; unmet demand is lost.

- Optimized purchasing: $34 spend, 4 unfulfilled B units, weighted shortage score 4.
- Cheaper-first: $32 spend, 2 unfulfilled A units, weighted shortage score 10.
- Shortage weights are assumed: A = 5, B = 1.
- Ending inventory differs: optimized A=3, B=0; cheaper-first A=1, B=1.

Cheaper-first fulfilled more units overall. Optimized purchasing
protected the higher-priority product in this example.

The optimizer maximizes weighted purchases each morning, not
whole-period fulfillment or profit. This experiment does not
establish that either policy is generally superior.

## Budget policies with real sales inputs

A represents product 85099B; B represents product 21212.
Two-day targets use January-June recorded positive sales.
July provides development demand inputs.

Assumptions: starting inventory of 100 units per product, a $300
daily budget, immediate delivery, and lost unmet demand.
Purchase costs are assumed at $3 for A and $2 for B.
Priority weighted are assumed at 5 for A and 1 for B.

Optimized purchasing spend $8,650, with 2,754 total shortage units
and a weighted shortage score of 6,762.
Cheaper-first spent $8,264, with 2,524 total shortage units
and a weighted shortage score of 8,968.

Optimized purchasing reduced weighted shortage by about 24.6%,
but spent more and left more units unfilfilled overall.
Neither policy is universally superior.

The optimizer maximizes weighted purchases each morning, not
whole-month fulfillment. Recorded positive sales are a demand proxy.
Product 21212 received the standard filters but has not received
the same detailed transaction investigation as product 85099B.
These are scenario results, not demonstrated retailer outcomes.

## July sensitivity and August evaluation

In July, with optimized purchasing and a two-day delivery delay, 
raising the daily budget from $300 to $400 reduced total shortage from 3,191 to 3,033 units:
158 fewer units short. Under the same policy and delay, 
the earlier increase from $200 to $300 reduced shortage by 528 units. 
The second budget increase helped less than the first.

For August, I’ll compare optimized and cheaper-first purchasing 
at a daily budget of $300 and a one-day delivery delay. 
Both start August 1 with 100 units of each product and nothing on order. 
I’ll keep the two-day stock targets calculated from January–June, unit costs, 
and priority weights unchanged. I’ll compare weighted shortage first and report 
total units short alongside it.

August repeated July's tradeoff. With a daily budget of 300 and a one-day
delivery delay, optimized purchasing had 1,761 fewer weighted shortage
points than cheaper-first, but left 223 more units short overall. It
protected more of the higher-priority product A.

