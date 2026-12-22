# Zouk Customer Retention

**Rishav Singh · December 2026**

Most customers in this dataset bought once and did not return. This project looks at which of them are worth contacting, what to show them, and how to find out whether a message makes any difference.

It was prepared as an assignment for Zouk's D2C retention team. All data is synthetic, no messages have been sent, and nothing here describes Zouk's real performance.

**Where to start:** the [presentation](docs/Zouk_Retention_Deck.pdf) covers the full story in 14 slides.

## Recommendation

Begin with a pilot of 5,000 customers in the first week of July, without a new discount. Hold back a similar group at random, compare the two, and expand only the campaigns that bring in extra contribution.

## What I found

### Most one-order customers should not be messaged now

Of 50,000 customers, 35,224 have exactly one delivered order. Only 10,637 of them can sensibly be contacted at the moment. Most of the others have not ordered for more than 260 days, and no customer in the past data bought again after that point.

![Customers removed by each contact rule](outputs/figures/11_who_can_be_contacted.png)

### The model is better than a simple recency list

I tested the model on five past dates, using only what was known on each date. In the most recent test, its top 5,000 customers included 227 of the 307 who went on to buy. A list sorted by most recent purchase included 178.

The advantage holds when the test is limited to customers we could contact: 174 of 240 buyers, against 137.

![Buyers found by the model and by simpler lists](outputs/figures/07_model_against_baselines.png)

### BOGO orders leave very little margin

A buy-one-get-one order brings in about ₹114 after product cost. A single sling or wallet brings in ₹416 on sale. BOGO buyers do not return noticeably more often either.

BOGO may still be useful for winning new customers or clearing stock, which this data cannot show. I would test it against a one-item offer before suggesting a change.

![Contribution and repeat rate for BOGO orders](outputs/figures/05_bogo.png)

### A plain message is a safer start than a coupon

A message without a discount pays for itself if orders rise by about 4%. With a ₹100 coupon, orders would need to rise by about 20%, because many coupons would go to people who were going to buy anyway.

If messages raised orders by 10%, the first week would bring in about ₹7,800, before shipping, payment and return-handling costs. That is a scenario, not a forecast. The main value of the pilot is learning whether messages work.

![Profit with and without a coupon](outputs/figures/14_profit_scenarios.png)

## The four campaigns

Each customer belongs to only one campaign.

| Campaign | Who it is for | Messaged in week 1 | Held back |
|---|---|---:|---:|
| [C1 Second purchase](docs/C1_brief.md) | One order in the past 180 days, not BOGO | 3,200 | 3,200 |
| [C2 Repeat buyers](docs/C2_brief.md) | Two or more orders, the last within 90 days | 922 | 923 |
| [C3 BOGO buyers](docs/C3_brief.md) | One BOGO order in the past 180 days | 292 | 293 |
| [C4 Closing window](docs/C4_brief.md) | One order, 181 to 230 days ago | 586 | 586 |
| **Total** | | **5,000** | **5,002** |

The recommended product is one the customer recently viewed or, if there is none, a category that people often buy next, in the same print where possible. Among past buyers we could have contacted, the recommended category was right 35% of the time and the exact product 16%. Showing everyone the best seller would have been right 21% and 1% of the time.

### A note on the held-back customers

The 5,002 held-back customers are good prospects who were left out at random, so the effect of the messages can be measured. They do not appear in `activation_week1.csv`, so that list alone does not show how well the ranking works. The full ranking is in `customer_decisions.csv`, under `repeat_probability_30d`.

Of these customers, 4,079 have one order and are marked "Hold out" in the decision file. The other 923 are repeat buyers and are listed in `outputs/experiment/group_assignment.csv`.

## Where to find each deliverable

| Deliverable | Location |
|---|---|
| Presentation | [PDF](docs/Zouk_Retention_Deck.pdf) · [PowerPoint](docs/Zouk_Retention_Deck.pptx) |
| Decision for every one-order customer | [`customer_decisions.csv`](outputs/customer_decisions.csv) |
| Week 1 contact list | [`activation_week1.csv`](outputs/activation_week1.csv) |
| Insight register | [`insight_register.csv`](outputs/insight_register.csv) |
| Data quality summary | [`data_quality_summary.csv`](outputs/data_quality_summary.csv) |
| Campaign briefs | [`docs/`](docs/) |
| Campaign audiences and 30-day plan | [`outputs/campaigns/`](outputs/campaigns/) |
| Validation results | [Report](docs/validation_report.md) · [Data](outputs/validation/) |
| Experiment design | [Report](docs/experiment_design.md) · [Data](outputs/experiment/) |
| Commercial model | [`commercial_model.xlsx`](outputs/commercial/commercial_model.xlsx) |
| Architecture and six-month roadmap | [Report](docs/architecture_and_roadmap.md) |
| Notebooks | [`notebooks/`](notebooks/) |

### Blank cells in the decision file

- `engagement_date` and `channel` are blank when no message is planned.
- `campaign_id` is blank when the customer does not currently qualify for a campaign.
- `incentive` is blank when no message is planned for week 1. "No incentive" means a message without a discount.
- `suppression_reason` is blank only for customers who receive a message in week 1.

Customers waiting for week 2 have a provisional date of 8 July 2026. The priority score is 0 for anyone who should not be contacted. The 922 repeat buyers in the week 1 list are not in the decision file, which covers one-order customers only.

## Running the project

You will need Python 3.12. The assignment data is not included in this repository.

**1. Add the data.** From the project folder, unzip the assignment into `data/`, so the seven CSV files are in `data/Zouk_Candidate_Package/`.

```bash
unzip ~/Downloads/Zouk_Candidate_Package.zip -d data
```

**2. Install the libraries.**

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

**3. Run the three notebooks.** This takes about two minutes. Each notebook checks its own results and stops if something is wrong.

```bash
jupyter nbconvert --to notebook --execute --inplace notebooks/0*.ipynb
```

To use a newer export, replace the CSV files and update `as_of_date`, `movement_date`, `week1_start` and `week1_end` in `config.yaml`. The last date in `test_dates` should be 42 days before `as_of_date`.

### Checking the July predictions

Once July orders are available, this command compares them with the predictions:

```bash
python check_july.py --orders data/july_orders.csv --items data/july_order_items.csv
```

The files need the same columns as `orders.csv` and `order_items.csv`. The items file is optional.

The script can also be tried on a past date where the outcome is known. It should report 307 buyers, with 134 in the top 1,000 and 227 in the top 5,000.

```bash
python check_july.py --orders data/Zouk_Candidate_Package/orders.csv --decisions outputs/validation/scores_2026-05-19.csv
```

## Limitations

- **Likely to buy does not mean influenced by a message.** The model finds likely buyers. Only the comparison with the held-back group can show whether messages bring extra orders.
- **The first week is a small test.** It can reliably detect a rise in orders of about 32% or more, so a smaller but still profitable effect could be missed.
- **The July estimate is uncertain.** The model expects about 332 buyers. It has recently been too optimistic about customers who are browsing, and allowing for that gives about 302.
- **Some patterns are unusually neat.** The sharp stop after 260 days probably comes from how the data was generated, and should be measured again on real customers.
- **Contact history is only partly covered.** Anyone messaged in the previous 7 days is left out. However, 35 people in the week 1 list received the old welcome message 8 to 13 days before their planned date.
- **Only the first week of the test is built.** Running it every week would require a record of past groups and messages, as described in the [architecture report](docs/architecture_and_roadmap.md).

## Use of AI

I used AI tools to help plan the work, write the code and draft the documents. I ran every notebook and reviewed the results.
