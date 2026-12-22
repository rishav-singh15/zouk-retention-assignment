# C4 Closing window

**Reach customers before they stop buying, with a reminder of points they already have.**

*All customers and orders are synthetic. No message has been sent, and no result describes Zouk's real performance.*

## Objective

An order before day 260, when buying stops.

## Supporting evidence

- In 156,920 past checks, nobody bought more than 260 days after their last order.
- The chance of buying starts to fade around day 240, so a message after that is too late. That is why this campaign stops at day 230.
- 1.6% of customers at 181 to 230 days bought within 30 days on past dates.

These are links, not causes.

## Who is in

- Exactly one delivered order, BOGO or not
- 181 to 230 days since the last order of any status

## Who is out

- An order is still pending
- No WhatsApp or email consent
- Messaged between 24 and 30 June 2026
- Viewed the same product twice since the last order. 95% of such customers bought within 30 days without this campaign

Each customer fits only one campaign, so nobody can get two competing messages.

## Audience size

| Group | Customers |
|---|---:|
| Eligible | 2,801 |
| Message in week 1 | 586 |
| Held back at random | 586 |
| Waiting for week 2 | 1,629 |

**Week 1 pool:** The 1,172 closest to day 230, because they have the least time left. The rest wait for week 2.

Audience file: `outputs/campaigns/C4_audience.csv`

## Product

The best next product, plus their points balance. The median balance in the message group is 79 points, and every customer's balance is in the audience file.

Most common main picks in week 1: Everyday Tote 30%, Handbag 27%, Laptop Bag 15%.

## Timing

- **Sent:** 1 to 7 July 2026.
- **Order:** people with a recent view go first, on 1 July (32 in this campaign). Then highest priority first.
- **How often:** at most two messages in 30 days, at least 14 days apart. The second goes only to people who view something new and have not ordered or returned anything since.

## Channel

WhatsApp if the customer opted in (528 people), otherwise email (58). Nothing in the data shows which works better, so this is a test idea and not a finding.

## Incentive

No new discount. Only a reminder of points already earned.

## Success metric

Extra orders per 100 people, compared with the held-back group, within 30 days and before day 260.

About 11 of the 586 people in the message group are expected to buy without any message. Only orders above the held-back group count as a result.

## Control group

Customers next to each other in the ranking are paired, and a coin flip decides who gets the message. The other person gets no marketing message for 30 days.

## When a customer leaves

They order, return an item, opt out, or their 30 days end. Stop the whole campaign if opt-outs pass 1%.

## Limits

Points did not bring people back more often in past data (36.3% against 37.7%, p = 0.22), so the reminder is a test. A redeemed point is still a cost to Zouk. The profit model includes only the usual level of points use, so watch it.
