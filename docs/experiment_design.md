# Experiment design and commercial model

**Half of every campaign is held back at random, because nobody yet knows whether messages create orders.**

*All customers and orders are synthetic. No message has been sent, and no result describes Zouk's real performance.*

## Why a test is needed

The only past campaign shows no clear effect. 4.82% of customers assigned to the welcome message bought within 30 days, against 4.52% of the control group. The gap is 0.30 points, with a 95% range from −0.31 to +0.91. The data dictionary also says the campaign has no built-in effect, so no uplift is claimed from it.

## Who may buy anyway, and who is worth testing

| Group | Customers | What we think | What we do |
|---|---:|---|---|
| Viewed the same product twice | 27 | About 95% buy without help | Leave alone, and count how many buy |
| Eligible, with a recent view or a recent order | Part of the week 1 pool | Some buy anyway, some may need a reminder | Test |
| Eligible, quiet for 31 to 230 days | Part of the week 1 pool | Few buy on their own, so there is room to help | Test |
| Dormant, over 260 days | 22,386 | Almost nobody buys | No message |

A high chance of buying does not mean a high response to a message. The test is the only way to tell them apart.

## The design

- **Unit:** the customer.
- **Eligible:** everyone in the week 1 pool of campaigns C1 to C4. That is 10,002 customers.
- **Allocation:** customers next to each other in each campaign's ranking are paired. A coin flip decides who gets the message. Someone left without a partner is held back.
- **Result:** 5,000 get a message and 5,002 are held back. On all seven traits checked, such as chance of buying and days since last order, the two groups look alike.
- **Reproducible:** the flips use a fixed seed, and `outputs/experiment/group_assignment.csv` records every customer's group. Keep this file.

| Campaign | Message | Held back |
|---|---:|---:|
| C1 Second bag | 3,200 | 3,200 |
| C2 Repeat buyers | 922 | 923 |
| C3 BOGO buyers | 292 | 293 |
| C4 Closing window | 586 | 586 |

## What is measured

- **Main measure:** the share of customers with a delivered order within 30 days, comparing everyone *as assigned*, even if a message failed to send.
- **Second measure:** contribution per customer, after message and discount cost.
- **Window:** 1 to 30 July, plus 12 days for orders to be delivered or returned. Final result on 11 August 2026 for week 1.
- **Guardrails:** opt-outs, complaints and returned orders.
- **Model against recency:** every C1 customer in the test has both ranks stored. The same test can then show which ranking finds people who respond.

## What the test can detect

Without a message, about 3.4% of the message group is expected to buy. With 80% power and a 5% error rate:

| True lift | Customers needed in each group |
|---:|---:|
| 5% | 183,400 |
| 10% | 47,000 |
| 20% | 12,300 |
| 30% | 5,700 |
| 40% | 3,400 |

- **Week 1 alone can only detect a lift of about 32%** (1.1 points). A smaller real effect would probably be missed.
- A 20% lift needs about 12,300 in each group. New customers add only about 940 to each group in a normal month. So everyone still eligible must be drawn again each month, with a fresh coin flip, and two or three months combined.

## Keeping the test clean

- One campaign per customer, and a customer's group never changes during the month.
- People held back get no marketing message for 30 days. Order updates and service messages continue.
- Do not send general broadcasts to either group, or send them to both.
- Do not build advertising audiences from the message list. Ads would then reach only one group.
- Site-wide sales are fine, because both groups see them.
- Check the send log against the group file every day.

## When to scale and when to stop

| Decision | Rule |
|---|---|
| **Scale** | The whole 95% range for extra contribution per customer is above zero |
| **Stop a campaign** | Opt-outs pass 1%, or the range rules out the 4% lift needed to break even |
| **Keep testing** | Anything in between |

## Attributed is not incremental

At a 10% lift, about 186 people in the message group would order.

- **Attributed revenue** counts all of them: ₹290,400.
- **Incremental revenue** counts only the 17 extra orders: ₹26,400.

The other 169 would have ordered anyway. Reporting the first number would overstate the campaign about 11 times.

## Commercial model for week 1

These lifts are scenarios, not forecasts.

| If messages lift orders by | Extra orders | Net revenue | Product cost | Message cost | Extra contribution, no discount | Extra contribution, ₹100 coupon |
|---:|---:|---:|---:|---:|---:|---:|
| 0% | 0 | ₹0 | ₹0 | ₹5,100 | −₹5,100 | −₹22,000 |
| 5% | 8 | ₹13,200 | ₹6,800 | ₹5,100 | ₹1,300 | −₹16,500 |
| 10% | 17 | ₹26,400 | ₹13,500 | ₹5,100 | ₹7,800 | −₹10,900 |
| 20% | 34 | ₹52,800 | ₹27,000 | ₹5,100 | ₹20,700 | ₹300 |
| 30% | 51 | ₹79,200 | ₹40,600 | ₹5,100 | ₹33,500 | ₹11,500 |

- **Assumptions:** 5,000 messages at ₹1.02 each, 169 buyers without any message, ₹1,558 net revenue and ₹798 product cost per order.
- **Break-even:** a 4.0% lift with no discount, and 19.7% with a ₹100 coupon. Most coupons would go to people who were buying anyway.
- **If browsers stay weak,** about 155 would buy without a message, and profit at a 10% lift falls to about ₹6,700.
- **Not included:** shipping, payment fees and returns, because the data has none. Real profit would be lower. The Excel file has a cell for them.
- **Opt-outs** are counted as people, not rupees. For the 3,200 messages in C1, the 1% stop rule means 32 people.

Live version: `outputs/commercial/commercial_model.xlsx`

## What holding people back costs

If messages really lift orders by 10%, holding back 5,002 people misses about ₹13,100 of contribution, or about ₹8,000 after the message cost saved. If messages do not work, it costs nothing. In return, Zouk learns whether to keep sending them.
