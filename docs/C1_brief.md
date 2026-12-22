# C1 Second bag

**Help good one-order customers place a second order by showing the right next product.**

*All customers and orders are synthetic. No message has been sent, and no result describes Zouk's real performance.*

## Objective

A second delivered order.

## Supporting evidence

- The first product predicts who returns: 32.7% of wallet buyers order again within 180 days, against 11.4% of luggage buyers.
- 48.2% of second orders keep the same print. Chance alone would give 10%.
- The three usual next categories cover 74.3% of second orders. The three best sellers cover 41.9%.

These are links, not causes.

## Who is in

- Exactly one delivered order, and it was not BOGO
- Last order, of any status, within the past 180 days

## Who is out

- An order is still pending
- No WhatsApp or email consent
- Messaged between 24 and 30 June 2026
- Viewed the same product twice since the last order. 95% of such customers bought within 30 days without this campaign

Each customer fits only one campaign, so nobody can get two competing messages.

## Audience size

| Group | Customers |
|---|---:|
| Eligible | 7,251 |
| Message in week 1 | 3,200 |
| Held back at random | 3,200 |
| Waiting for week 2 | 851 |

**Week 1 pool:** The 6,400 with the highest priority score (chance of buying × margin of the recommended product − message cost). The rest wait for week 2.

Audience file: `outputs/campaigns/C1_audience.csv`

## Product

The product they viewed since their last order. If they viewed nothing, the usual next category in their own print. Two backup picks from other categories are shown below it.

Most common main picks in week 1: Handbag 26%, Everyday Tote 26%, Laptop Bag 18%.

## Timing

- **Sent:** 1 to 7 July 2026.
- **Order:** people with a recent view go first, on 1 July (292 in this campaign). Then highest priority first.
- **How often:** at most two messages in 30 days, at least 14 days apart. The second goes only to people who view something new and have not ordered or returned anything since.

## Channel

WhatsApp if the customer opted in (2,853 people), otherwise email (347). Nothing in the data shows which works better, so this is a test idea and not a finding.

## Incentive

None. No new discount.

## Success metric

Extra orders per 100 people, compared with the held-back group, within 30 days.

About 93 of the 3,200 people in the message group are expected to buy without any message. Only orders above the held-back group count as a result.

## Control group

Customers next to each other in the ranking are paired, and a coin flip decides who gets the message. The other person gets no marketing message for 30 days.

## When a customer leaves

They order, return an item, opt out, or their 30 days end. Stop the whole campaign if opt-outs pass 1%.

## Limits

The message shows people what they would probably like. Whether it makes them buy is unknown, and only the held-back group can show it.
