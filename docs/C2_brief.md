# C2 Repeat buyers

**Reach recent repeat buyers with a next product based on their latest order.**

*All customers and orders are synthetic. No message has been sent, and no result describes Zouk's real performance.*

## Objective

The next delivered order.

## Supporting evidence

- Repeat buyers are 24% of customers and bring 45% of contribution.
- 6.3% reorder within 30 days when their last order was within 90 days. For customers like those in C1 it is 2.3%.

These are links, not causes.

## Who is in

- Two or more delivered orders
- Last order, of any status, within the past 90 days

## Who is out

- An order is still pending
- No WhatsApp or email consent
- Messaged between 24 and 30 June 2026
- Viewed the same product twice since the last order. 95% of such customers bought within 30 days without this campaign

Each customer fits only one campaign, so nobody can get two competing messages.

## Audience size

| Group | Customers |
|---|---:|
| Eligible | 1,845 |
| Message in week 1 | 922 |
| Held back at random | 923 |

**Week 1 pool:** Everyone eligible.

Audience file: `outputs/campaigns/C2_audience.csv`

## Product

The same rules as C1, using their latest delivered order as the starting point.

Most common main picks in week 1: Everyday Tote 34%, Handbag 32%, Flap Sling 12%.

## Timing

- **Sent:** 1 to 4 July 2026.
- **Order:** people with a recent view go first, on 1 July (59 in this campaign). Then highest priority first.
- **How often:** at most two messages in 30 days, at least 14 days apart. The second goes only to people who view something new and have not ordered or returned anything since.

## Channel

WhatsApp if the customer opted in (832 people), otherwise email (90). Nothing in the data shows which works better, so this is a test idea and not a finding.

## Incentive

None. No new discount.

## Success metric

Extra orders per 100 people, compared with the held-back group, within 30 days.

About 57 of the 922 people in the message group are expected to buy without any message. Only orders above the held-back group count as a result.

## Control group

Customers next to each other in the ranking are paired, and a coin flip decides who gets the message. The other person gets no marketing message for 30 days.

## When a customer leaves

They order, return an item, opt out, or their 30 days end. Stop the whole campaign if opt-outs pass 1%.

## Limits

Many of these customers would reorder anyway. A high buy rate in this group is not proof that the message works. They are ranked by a simple past rate for their recency, not by the model.
