# C1: Helping one-order customers find their next product

*Synthetic data. No message has been sent.*

**Goal:** a second delivered order, without a new discount.

## Why I would test this

The first purchase says a lot about the next one. Customers often move to a new category but stay with the same print. Someone who bought an office bag, for example, is most often shown a laptop bag in that print.

I would like to find out whether showing the right next product is enough to bring more people back, before anyone reaches for a discount.

## What the data suggests

- 32.7% of customers whose first product was a wallet order again within 180 days. For luggage it is 11.4%.
- 48.2% of second orders keep the same print, against 10% by chance.
- Three usual next categories cover 74.3% of second orders. The three best sellers cover 41.9%.

## Audience

**Included:** exactly one delivered order, not BOGO, with the last order of any status in the past 180 days.

**Left out:** customers with a pending order, no WhatsApp or email consent, a marketing message between 24 and 30 June 2026, or two views of the same product since their last order.

| Group | Customers |
|---|---:|
| Eligible | 7,251 |
| Message in week 1 | 3,200 |
| Held back at random | 3,200 |
| Waiting for week 2 | 851 |

Customer list: `outputs/campaigns/C1_audience.csv`

I would start with the 6,400 people with the highest priority score: chance of buying × margin of the recommended product, minus the message cost. The other 851 are looked at again in week 2 with fresh data.

## What they would see

The product they viewed since their last order. If they viewed nothing, the usual next category in their own print. Two other picks from different categories sit below it. The most common main picks are Handbag 26%, Everyday Tote 26%, Laptop Bag 18%.

## Timing, channel and frequency

- **When:** 1 to 7 July 2026. The 292 people with a recent view go first, because interest fades within days.
- **Channel:** WhatsApp for the 2,853 people who opted in, and email for the other 347. The data does not show which works better, and this test will not either, because channel depends on who opted in. A fair comparison would need its own test.
- **Follow-up:** At most one follow-up in July, at least 14 days after the first message, and only if the customer views something new and has not ordered or returned anything since.
- **Incentive:** none.

## How I would measure it

Extra delivered orders per 100 people within 30 days, compared with the held-back half. About 93 of the 3,200 people messaged are expected to buy anyway, so only orders above the held-back group count.

I would pause the campaign if opt-outs pass 1%.

## What could change my mind

- If the held-back group buys just as often, relevance alone is not enough. I would look at timing and product choice before trying a discount.
- Among past buyers we could have contacted, the main pick matched the category 35% of the time. If the real rate is much lower, the recommendation needs work first.

## If it works

I would turn it into a weekly journey with the retention team, and check whether the best recommendation depends on what the customer bought first.
