# C3: Can BOGO buyers come back without another offer?

*Synthetic data. No message has been sent.*

**Goal:** a second order at the regular price from customers who first bought on buy one, get one (BOGO).

## Why I would test this

A delivered BOGO order brings ₹114 after product cost. One sling or wallet on sale brings ₹416. So it matters whether these customers need another offer to return.

Many of them do not seem to. That makes this a small campaign with a useful question behind it.

## What the data suggests

- Among BOGO buyers who ordered again, 64.3% did so with no promotion. 41.7% used neither a promotion nor loyalty points.
- They return about as often as customers whose first order had no promotion: 19.3% against 20.0% for slings, and 31.4% against 34.3% for wallets, within 180 days. Neither gap is clear of chance.

## Audience

**Included:** exactly one delivered order, bought on BOGO, with the last order of any status in the past 180 days.

**Left out:** customers with a pending order, no WhatsApp or email consent, a marketing message between 24 and 30 June 2026, or two views of the same product since their last order.

| Group | Customers |
|---|---:|
| Eligible | 585 |
| Message in week 1 | 292 |
| Held back at random | 293 |

Customer list: `outputs/campaigns/C3_audience.csv`

Everyone eligible enters in week 1.

## What they would see

One matching product at its regular price, with two other picks below it. No BOGO and no sale. The most common main picks are Handbag 66%, Office Bag 26%, Flap Sling 3%.

## Timing, channel and frequency

- **When:** 1 to 7 July 2026, with the 26 recent viewers first.
- **Channel:** WhatsApp for the 268 people who opted in, and email for the other 24. The data does not show which works better, and this test will not either, because channel depends on who opted in. A fair comparison would need its own test.
- **Follow-up:** At most one follow-up in July, at least 14 days after the first message, and only if the customer views something new and has not ordered or returned anything since.
- **Incentive:** none. That is the point of the test.

## How I would measure it

Extra contribution per person within 30 days, compared with the held-back half. Contribution matters more than orders here, because the question is about margin. Only about 9 of the 292 people messaged are expected to buy anyway, so one month will not settle it. One person has no partner in the pairing, is held back, and is reported separately.

I would pause the campaign if opt-outs pass 1%.

## What could change my mind

I do not know what BOGO is meant to do at Zouk. If it wins new customers or clears stock, those benefits belong next to the ₹114.

This campaign asks whether past BOGO buyers return without another offer. It cannot say whether BOGO is the right way to win customers in the first place. That needs its own test, comparing BOGO with a one-item offer.

## If it works

I would look at keeping discounts for the cases where they change the decision, and plan the BOGO test with the merchandising team.
