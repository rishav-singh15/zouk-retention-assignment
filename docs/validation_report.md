# Validation report

**The model finds more buyers than a recency list on every past date tested, including among customers we could contact. It guesses too high for customers who are browsing.**

*All customers and orders are synthetic. No message has been sent, and no result describes Zouk's real performance.*

## What was predicted

For every customer with exactly one delivered order: will they place an order in the next 30 days that is later delivered?

## How the past tests work

1. Go back to a past date and use only what was known that day.
2. Train on earlier dates, at least 42 days before the test date. That is 30 days to buy and 12 days for orders to settle.
3. Rank everyone, then count how many real buyers are in the top 5,000.

- The final model learned from 399,882 past checks with 6,076 buyers, on 19 dates from November 2024 to May 2026.
- Consent and stock were never used by the model, because they are only known for 30 June 2026.
- The main test date is 19 May 2026. A test on 31 May would miss about 30 buyers whose orders were still pending.
- 30 June 2025 was kept out of all training.

## Main result: 19 May 2026

33,520 customers, 307 of whom bought.

| Method | AUC | Buyers in top 1,000 | Buyers in top 5,000 | Share of buyers found | Lift over random |
|---|---:|---:|---:|---:|---:|
| RFM score | 0.836 | 31 | 159 | 52% | 3.5x |
| Recency | 0.867 | 97 | 178 | 58% | 3.9x |
| **Logistic regression** | 0.910 | 134 | 227 | 74% | 5.0x |
| Gradient boosting | 0.909 | 143 | 225 | 73% | 4.9x |

- **AUC** is the chance that a real buyer is ranked above a non-buyer. 0.5 is a coin flip.
- The model's top 5,000 holds **31 to 67 more buyers** than recency (95% range from 1,000 resamples).
- Gradient boosting did slightly better in the top 1,000 and no better in the top 5,000. The simpler model was kept because every score can be explained.

## All five test dates

| Test date | Customers | Buyers | RFM, top 5,000 | Recency, top 5,000 | Model, top 5,000 | Buyers the model predicted |
|---|---:|---:|---:|---:|---:|---:|
| 30 Jun 2025 | 17,984 | 295 | 160 | 165 | 212 | 313 |
| 21 Sep 2025 | 22,304 | 338 | 216 | 214 | 250 | 324 |
| 20 Nov 2025 | 25,505 | 351 | 194 | 199 | 258 | 356 |
| 18 Feb 2026 | 29,864 | 325 | 146 | 168 | 229 | 346 |
| 19 May 2026 | 33,520 | 307 | 159 | 178 | 227 | 347 |

## Does it still work for people we could contact?

The results above count everyone, including customers we would never message. Some of those are the easiest to predict, such as people who viewed the same product twice. So the test was repeated without customers who had a pending order, more than 230 days since their last order, two views of the same product, or a message in the last 7 days.

| Test date | Customers | Buyers | Recency, top 5,000 | Model, top 5,000 |
|---|---:|---:|---:|---:|
| 30 Jun 2025 | 11,013 | 222 | 128 | 159 |
| 21 Sep 2025 | 11,039 | 264 | 172 | 186 |
| 20 Nov 2025 | 11,716 | 272 | 157 | 192 |
| 18 Feb 2026 | 12,345 | 254 | 137 | 171 |
| 19 May 2026 | 11,555 | 240 | 137 | 174 |

The model still finds more buyers on all five dates. Past consent is unknown, so this is close to the real campaign audience but not exactly the same.

## Can the probabilities be trusted?

Across the five dates the model predicted 1,687 buyers, and 1,616 bought.

| Predicted chance | Customers | Predicted rate | Real rate | 95% range of the real rate |
|---|---:|---:|---:|---:|
| under 0.1% | 63,155 | 0.01% | 0.00% | 0.00% to 0.01% |
| 0.1-1% | 15,529 | 0.75% | 0.68% | 0.56% to 0.82% |
| 1-2% | 33,930 | 1.39% | 1.48% | 1.36% to 1.61% |
| 2-5% | 11,215 | 2.70% | 2.43% | 2.17% to 2.74% |
| 5-10% | 3,140 | 7.18% | 7.17% | 6.32% to 8.12% |
| 10-25% | 1,710 | 14.38% | 12.46% | 10.98% to 14.11% |
| over 25% | 498 | 63.87% | 59.84% | 55.47% to 64.05% |

## Results by segment, five dates together

| Segment | Customers | Predicted buyers | Real buyers | Predicted rate | Real rate |
|---|---:|---:|---:|---:|---:|
| Ready to buy | 196 | 187 | 186 | 95.3% | 94.9% |
| Unresolved | 450 | 91 | 92 | 20.3% | 20.4% |
| Browsing | 2,422 | 271 | 194 | 11.2% | 8.0% |
| New | 6,773 | 385 | 392 | 5.7% | 5.8% |
| Quiet | 37,167 | 511 | 511 | 1.4% | 1.4% |
| Closing window | 18,941 | 236 | 241 | 1.2% | 1.3% |
| Dormant | 63,228 | 6 | 0 | 0.0% | 0.0% |

### The weak spot: Browsing

- On 19 May the model predicted 76 buyers among Browsing customers, and 40 bought.
- The reason is a trend. 18% of Browsing customers bought in November 2024, and 5% in May 2026. Many more people browse, but the number who buy has stayed near 40.
- The model learns from the average of all 19 dates, so it expects too much from today's browsers.
- Nothing was tuned after finding this. Changing the model to improve a known test date would make the test meaningless.

## What to expect in July

| Segment | Customers | Predicted buyers |
|---|---:|---:|
| Ready to buy | 30 | 29 |
| Unresolved | 81 | 17 |
| Browsing | 868 | 82 |
| New | 1,145 | 66 |
| Quiet | 6,350 | 86 |
| Closing window | 4,364 | 52 |
| Dormant | 22,386 | 1 |
| **Total** | **35,224** | **332** |

The model expects about 332 buyers. If browsers keep buying at their recent lower rate, the total would be about 302. These are two planning scenarios, not a statistical range.

## Recommendations

Tested on 3,914 past buyers from 12 dates. A pick is right if any item in their next delivered order matches it.

| Rule | Right category | Right product |
|---|---:|---:|
| Best seller for everyone | 21.1% | 0.9% |
| Next category, same print | 25.1% | 4.8% |
| Full rule, viewed product first | 42.2% | 26.0% |
| Full rule, all three picks | 74.9% | 32.7% |

- With a recent view, the product is right 88% of the time. Without one, it is right 5% of the time, so those picks are a sensible guess.
- **For people we could contact the rates are lower.** Among 3,040 such buyers, the main pick matched the category 35.1% of the time and the exact product 16.2%. The best seller matched 20.6% and 0.9%. One of the three picks matched the category for 73.0%. These are the figures to expect in a campaign.
- These rates cover people who did buy. They are not conversion rates.
- Best sellers count every order placed, delivered or not, because they measure demand. Products a customer has already ordered are not picked again as next-category or backup products, even if they were returned.
- In the past tests, average category margins use the full product list, including later launches. This only affects which next category is picked first.
- 97 customers get a substitute because the product they viewed is out of stock. That rule came up only once in the past tests, so it is not proven.

## Limits

- **19 May is not fully blind.** It was looked at while choosing the inputs. July is the true blind test.
- **Likely to buy is not the same as persuaded by a message.** Only the held-back group can show who responds.
- **Some patterns are too neat.** The hard stop at day 260 and the 95% buy rate after a repeat view look like the way the data was made. Real results would be messier.
- **Not all browsing is recorded,** so some interest is missed.
- **The sort order is only as good as recent behaviour.** Rescore every week, because browsing predicts only about seven days ahead.

## How to check July

```
python check_july.py --orders data/july_orders.csv --items data/july_order_items.csv
```

Source files: `outputs/validation/` and notebook 2.
