# Architecture and six-month roadmap

**One command turns seven exported tables into a checked week 1 list. Running it every week also needs a memory of past groups and messages, and live consent.**

*All customers and orders are synthetic. No message has been sent, and no result describes Zouk's real performance.*

## How it fits together

```mermaid
flowchart LR
  A[Seven tables exported to CSV] --> B[Notebook 1: checks, history, segments]
  B --> C[Notebook 2: scores and product picks]
  C --> D[Notebook 3: rules, coin flip, lists]
  D --> E[Weekly list for the messaging tool]
  D --> F[Test groups]
  E --> G[Send log, opt-outs, orders]
  F --> H[Compare message with held back]
  G --> H
  G --> M[Customer memory: groups, messages, consent]
  F --> M
  M -. to be added .-> D
  G --> A
```

All dates, limits and costs are in `config.yaml`.

## The weekly run

1. **Export** the seven tables, up to yesterday.
2. **Set the dates** in `config.yaml`: `as_of_date`, `movement_date`, `week1_start` and `week1_end`.
3. **Run one command.** It stops if a file is missing, a total does not add up, or a rule breaks.
4. **Review** the campaign summary and the list. A person approves it.
5. **Upload** the list to the messaging tool as a CSV.
6. **Before each daily send,** remove anyone who has ordered, returned an item, opted out or viewed the same product twice.
7. **Bring back** the send log, opt-outs and orders.
8. **Compare** the message and held-back groups once their 30 days and 12 settling days are over.

## Remembering customers between runs

Today the pipeline builds the first week of a test from one fixed export. If it is run again next week with new customers, the pairs change, and someone held back in week 1 could get a message in week 2. This is the main thing to fix before regular use.

I would add a small set of records that every run reads first:

| Record | Why it is needed |
|---|---|
| Test groups | Each customer keeps their first group |
| Messages sent | One contact limit across all campaigns |
| Consent and opt-outs | The latest choice is always respected |
| Orders and returns after a message | Results can be measured |
| Run history | Running twice cannot send twice |

Only customers who are new to the test would get a coin flip. The final list would be checked against the latest orders, returns and consent just before sending.

## How customers change state

| Event | What changes |
|---|---|
| Orders again, and it is delivered | Moves to repeat buyers. New picks are based on the latest order |
| Places an order that is still pending | Becomes Unresolved. No message until the outcome is known |
| Returns an item | Leaves the current campaign |
| Views a product | Moves to Browsing, and that product becomes the main pick |
| Views the same product twice | Becomes Ready to buy, and is left alone |
| Goes quiet | Moves from New to Quiet (day 31), Closing window (day 181) and Dormant (day 261) |
| Opts out | Suppressed from that channel at once |

## Checks and monitoring

| What to watch | How often | When to act (proposed) |
|---|---|---|
| Missing files, broken joins, wrong totals | Every run, automatic | Any failure stops the run |
| Consent errors in the list | Every run, automatic | Any error stops the run |
| Opt-outs | Daily | Above 1%, stop the campaign |
| Held-back customers who got a message | Daily | Any case |
| Predicted against real buyers | Monthly, with `check_july.py` | More than 15% apart |
| Model against a recency list | Monthly | If recency wins, look into it and use the recency list until it is fixed. A weaker month should not stop the team from getting a list |
| Buy rate of Browsing customers | Monthly | It fell from 18% to 5% in 18 months. If it keeps falling, retrain with more weight on recent dates |
| The day buying stops | Every three months | Re-measure on real data before trusting 260 |

## What works now, and what needs more

| Ready now, with files | Needs data or integration | Needs an experiment |
|---|---|---|
| Data checks, segments, scores, picks | Live consent and order status | Whether messages create orders |
| Contact rules, four audiences, week 1 list | A connection to the messaging tool, both ways | WhatsApp or email |
| Coin flip and week 1 group file | Daily website events, and a memory of past groups and messages | Who responds to a message |
| Profit model | Cost of shipping, fees and returns | BOGO against a one-item offer |

## Six-month roadmap

This order is based only on the supplied data. I would first want to understand the retention team's current campaigns, calendar and priorities, and I expect the order to change as we learn what works and what the team can keep running.

### First 30 days

| Days | What I would work on |
|---|---|
| 1 to 7 | Learn how current campaigns run, agree on definitions and success measures, and check what data is available |
| 8 to 14 | Fit the pipeline to the real exports, add the customer records above, and prepare a trial list that is not sent |
| 15 to 21 | Go through individual recommendations with the retention team, then start an approved pilot |
| 22 to 30 | Refresh the audience, check delivery and the held-back group, and follow opt-outs |

**Delivered by day 30:** a checked weekly audience, lasting test groups and a first report on delivery and opt-outs. The effect on orders comes later, 42 days after the pilot starts: 30 days to buy and 12 for orders to settle.

### Projects

| Month and project | Problem | What the team gets | Depends on | Effort | Owner | Success measure |
|---|---|---|---|---|---|---|
| **1. Second-purchase pilot** | Most customers buy once | A checked weekly audience and lasting test groups | CRM export, consent, campaign history | 3 to 4 weeks | Data science intern with the retention lead | Audience approved by the team, with no consent or control-group errors |
| **2. BOGO economics** | BOGO brings ₹114 an order | A test of BOGO against a one-item offer | Margin, stock and acquisition cost data | 3 weeks | Merchandising lead | Contribution per eligible customer |
| **3. First measured result** | One wave may be too small to judge | A decision to scale, revise or keep testing | Settled orders and enough customers | 2 weeks | Retention lead | A decision backed by the 95% range, even if it is "keep testing" |
| **4. Browsing trigger pilot** | Interest fades within a week | A message, or a choice to stay silent, within a day of a view | Daily events, stock and consent feeds | 4 weeks | Engineering | Under 24 hours from view to decision, with contribution measured |
| **5. Who responds, not who buys** | Likely buyers may not need a message | A study of whether targeting by response beats the current rules, only if there is enough test data | Randomised data from months 1 to 4 | 4 weeks | Data science | Extra contribution per 1,000 messages, or a clear "not enough data yet" |
| **6. Next journeys** | One journey may not suit every product, and store orders are separate | A feasibility check on journeys by product and on linking store and online customers | Product history, customer IDs, approvals | 3 weeks | Data science with data engineering | An agreed plan, or a clear reason not to go ahead |

A smaller item to add when the messaging tool is connected: a service message after a returned order. After a returned first order, 14.8% placed a delivered order within 180 days, against 22.7% when it was delivered.

Effort and owners are proposals for the team to correct.
