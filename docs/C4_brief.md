# C4: One reminder before the buying window closes

*Synthetic data. No message has been sent.*

**Goal:** an order before day 260, when buying stops in this data.

## Why I would test this

Winning back customers who left long ago sounds attractive, but this data gives no sign that it works: nobody bought more than 260 days after their last order. The chance starts to fade around day 240.

The exact day is probably a feature of the synthetic data. The practical question is still a good one: is it better to reach people shortly before they go quiet for good?

## What the data suggests

- 1.6% of customers at 181 to 230 days bought within 30 days. After day 260 it was 0 in 156,920 past checks.
- Loyalty points show no clear effect on coming back: 36.3% of people who used them ordered again, against 37.7% of others (p = 0.22). So the points reminder is an open question, not a proven tool.

## Audience

**Included:** exactly one delivered order, BOGO or not, and 181 to 230 days since the last order of any status on 30 June 2026.

**Left out:** customers with a pending order, no WhatsApp or email consent, a marketing message between 24 and 30 June 2026, or two views of the same product since their last order.

| Group | Customers |
|---|---:|
| Eligible | 2,801 |
| Message in week 1 | 586 |
| Held back at random | 586 |
| Waiting for week 2 | 1,629 |

Customer list: `outputs/campaigns/C4_audience.csv`

Week 1 takes the 1,172 people closest to day 230, because they have the least time left.

## What they would see

The best next product, with a reminder of the points they already have. The median balance in the message group is 79 points, and the customer list shows every balance. The most common main picks are Everyday Tote 30%, Handbag 27%, Laptop Bag 15%.

## Timing, channel and frequency

- **When:** 1 to 7 July 2026. People are chosen at day 181 to 230 and messaged by day 237 at the latest, before buying fades.
- **Channel:** WhatsApp for the 528 people who opted in, and email for the other 58. The data does not show which works better, and this test will not either, because channel depends on who opted in. A fair comparison would need its own test.
- **Follow-up:** At most one follow-up in July, at least 14 days after the first message, and only if the customer views something new and has not ordered or returned anything since.
- **Incentive:** no new discount, only points already earned.

## How I would measure it

Extra delivered orders per 100 people within 30 days, compared with the held-back half. About 11 of the 586 people messaged are expected to buy anyway.

I would pause the campaign if opt-outs pass 1%.

## What could change my mind

- Points are not free. If the reminder makes more people redeem them, that cost has to come out of the result.
- On real data the window may close earlier, later or more slowly. I would measure it again before using day 260.

## If it works

I would test whether the right moment depends on the product. Someone who bought luggage may have a very different reason to return from someone who bought a wallet.
