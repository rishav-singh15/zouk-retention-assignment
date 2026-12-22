# Architecture and six-month roadmap

**One command turns seven exported tables into a checked weekly list. It works with files today, and needs live feeds to run by itself.**

*All customers and orders are synthetic. No message has been sent, and no result describes Zouk's real performance.*

## How it fits together

```mermaid
flowchart LR
  A[Seven tables exported to CSV] --> B[Notebook 1: checks, history, segments]
  B --> C[Notebook 2: scores and product picks]
  C --> D[Notebook 3: rules, coin flip, lists]
  D --> E[Weekly list for the messaging tool]
  D --> F[Group file kept for the test]
  E --> G[Send log, opt-outs, orders]
  F --> H[Compare message with held back]
  G --> H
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

**One gap to close:** the notebooks plan week 1 of a test. For later weeks, customers already in the test must keep their first group. That needs the group file fed back in, which is part of the first roadmap project.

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
| Buy rate of Browsing customers | Monthly | It fell from 18% to 5% in 18 months. If it keeps falling, retrain with more weight on recent dates |
| The day buying stops | Every three months | Re-measure on real data before trusting 260 |

## What works now, and what needs more

| Ready now, with files | Needs data or integration | Needs an experiment |
|---|---|---|
| Data checks, segments, scores, picks | Live consent and order status | Whether messages create orders |
| Contact rules, four audiences, week 1 list | A connection to the messaging tool, both ways | WhatsApp or email |
| Coin flip and group file | Daily website events | Who responds to a message |
| Profit model | Shipping, fees and stock levels | BOGO against a one-item offer |

## Six-month roadmap

**First 30 days:** a weekly second-purchase list, delivered every Monday with a control group report.

| Month and project | Problem | What the team gets | Depends on | Effort | Owner | Success measure |
|---|---|---|---|---|---|---|
| **1. Weekly second-purchase list** | Most customers buy once | A list every Monday and a control group report | CRM export, group file fed back in | 3 weeks | Data science intern with the retention lead | Four lists sent on time, no consent errors |
| **2. BOGO test** | BOGO earns ₹114 an order | A one-item offer tested against BOGO on slings and wallets | Merchandising, finance | 3 weeks | Merchandising lead | Contribution per visitor or customer |
| **3. Combined message result** | One wave is too small to judge | A go or stop decision on messages | Two or three monthly waves, each with a fresh coin flip | 2 weeks | Retention lead | The range on extra contribution is clear of zero, or the campaign stops |
| **4. Daily browsing trigger** | Interest fades within a week | A message, or a decision to stay silent, within a day | Website events and consent feeds | 4 weeks | Engineering | Under 24 hours from view to decision |
| **5. Who responds, not who buys** | Likely buyers get messages they don't need | Targeting by proven response | Test data from months 1 to 4 | 4 weeks | Data science | More extra orders per 1,000 messages than month 1 |
| **6. One customer view** | Store and online orders are separate | The same rules for store customers | Store and online IDs joined | 6 weeks | Data engineering | Share of store orders matched to a customer |

A smaller item to add when the messaging tool is connected: a service message after a returned order. After a returned first order, 14.8% placed a delivered order within 180 days, against 22.7% when it was delivered.

Effort and owners are proposals for the team to correct.
