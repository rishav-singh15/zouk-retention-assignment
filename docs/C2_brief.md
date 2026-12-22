# C2: Keeping recent repeat buyers engaged

*Synthetic data. No message has been sent.*

**Goal:** the next order from customers who already know the brand.

## Why I would test this

Repeat buyers are 24% of customers and bring 45% of contribution. That is a reason to be careful with them, not to message them more.

My starting idea is that a relevant suggestion is more useful to these customers than a general promotion. Many of them would order again anyway, so this campaign has to prove that it adds something.

## What the data suggests

- 6.3% reorder within 30 days when their last order was in the past 90 days. For customers like those in C1 it is 2.3%.
- The more recent the last order, the higher the rate: 16.6% in the first two weeks, and about 3% after a month.

## Audience

**Included:** two or more delivered orders, with the last order of any status in the past 90 days.

**Left out:** customers with a pending order, no WhatsApp or email consent, a marketing message between 24 and 30 June 2026, or two views of the same product since their last order.

| Group | Customers |
|---|---:|
| Eligible | 1,845 |
| Message in week 1 | 922 |
| Held back at random | 923 |

Customer list: `outputs/campaigns/C2_audience.csv`

Everyone eligible enters in week 1.

## What they would see

The same rules as C1, starting from their latest delivered order. The most common main picks are Everyday Tote 34%, Handbag 32%, Flap Sling 12%.

## Timing, channel and frequency

- **When:** 1 to 4 July 2026. Their recent orders put them near the top of the sending list.
- **Channel:** WhatsApp for the 832 people who opted in, and email for the other 90. The data does not show which works better, and this test will not either, because channel depends on who opted in. A fair comparison would need its own test.
- **Follow-up:** At most one follow-up in July, at least 14 days after the first message, and only if the customer views something new and has not ordered or returned anything since.
- **Incentive:** none.

## How I would measure it

Extra delivered orders per 100 people within 30 days, compared with the held-back half. About 57 of the 922 people messaged are expected to buy anyway, the highest share of the four campaigns. One person has no partner in the pairing, is held back, and is reported separately.

I would pause the campaign if opt-outs pass 1%.

## What could change my mind

- The next-category rules come from first and second orders. They may not hold for a third or fourth, so I would check these picks separately.
- These customers are ranked by a simple past rate, not by the model.
- If opt-outs are higher here than in the other campaigns, I would stop. Losing a loyal customer's consent could cost more than one extra order brings.

## If it works

I would build recommendations that change with the whole purchase history, and test whether these customers like being introduced to new prints and categories.
