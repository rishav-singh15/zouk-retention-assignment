# Zouk customer retention

Rishav Singh · December 2026

I looked at how Zouk could use purchase history and browsing to find customers worth contacting, choose what to show them, and measure whether messages bring extra profitable orders.

## What I found

- Of 50,000 customers, 35,224 have exactly one delivered order. 10,637 of them can be contacted now. Most of the rest have been silent for over 260 days.
- On the latest past test, the model's top 5,000 held 227 of 307 buyers. A most-recent-first list held 178. Among customers we could contact, it was 174 of 240, against 137.
- The recommended category matched the next purchase for 42.2% of past buyers, and for 35.1% of those we could contact. A best seller matched about 21%.
- A buy-one-get-one order brings ₹114 after product cost, with no clear repeat advantage.
- Four campaigns give a week 1 list of 5,000 customers, with 5,002 held back to compare.
- If messages lift orders by 10%, week 1 brings about ₹7,800 of extra contribution, before shipping, payment and return-handling costs.

**What I recommend:** start with a pilot, add no new discount, and expand only what brings extra contribution.

*All customers and orders are synthetic. No message has been sent, and no result describes Zouk's real performance.*

**Start here:** [presentation (PDF)](docs/Zouk_Retention_Deck.pdf) · [campaign briefs](docs/) · [validation report](docs/validation_report.md) · [experiment design](docs/experiment_design.md) · [profit model](outputs/commercial/commercial_model.xlsx) · [architecture and roadmap](docs/architecture_and_roadmap.md)

AI tools helped plan the work, write the code and draft the documents. I ran every notebook and reviewed the results.

## Where to put the data

The assignment files are not included here. Unzip them into `data/`, so the seven CSVs sit in `data/Zouk_Candidate_Package/`. Ignore the extra `__MACOSX` folder.

```
unzip ~/Downloads/Zouk_Candidate_Package.zip -d data
```

## Setup

You need Python 3.12. On an M1 Mac, use macOS 12 or later.

```
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Run everything

From the project folder:

```
jupyter nbconvert --to notebook --execute --inplace notebooks/0*.ipynb
```

This takes about two minutes. It runs the three notebooks in order and stops at the first error. Each notebook ends with a list of checks that must all say PASS.

**For a new date:** put the new CSVs in `data/`, then change `as_of_date`, `movement_date`, `week1_start` and `week1_end` in `config.yaml`. The last date in `test_dates` should be `as_of_date` minus 42 days. Run the same command.

## Check the predictions against July

```
python check_july.py --orders data/july_orders.csv --items data/july_order_items.csv
```

The files need the same columns as `orders.csv` and `order_items.csv`. The items file is optional. The script prints real against predicted buyers, buyers in the top 1,000 and 5,000, results by segment, and how often the picks were right. It saves `outputs/july_check.csv`.

To try it today on a past date where the answer is known:

```
python check_july.py --orders data/Zouk_Candidate_Package/orders.csv --decisions outputs/validation/scores_2026-05-19.csv
```

It should report 307 buyers, 134 in the top 1,000 and 227 in the top 5,000.

## Where each deliverable is

| The brief asks for | File |
|---|---|
| Presentation | `docs/Zouk_Retention_Deck.pptx`, and the same as a PDF |
| Notebooks and dependencies | `notebooks/`, `requirements.txt`, `config.yaml` |
| Insight register | `outputs/insight_register.csv` |
| Data quality summary | `outputs/data_quality_summary.csv` |
| Customer decisions, one row per one-order customer | `outputs/customer_decisions.csv` |
| Week 1 list | `outputs/activation_week1.csv` |
| Four campaign briefs | `docs/C1_brief.md` to `docs/C4_brief.md` |
| Four audience files | `outputs/campaigns/C1_audience.csv` to `C4_audience.csv` |
| 30-day plan | `outputs/campaigns/30_day_plan.csv` |
| Validation results | `docs/validation_report.md`, `outputs/validation/` |
| Experiment design | `docs/experiment_design.md`, `outputs/experiment/` |
| Commercial model | `outputs/commercial/commercial_model.xlsx` |
| Architecture and roadmap | `docs/architecture_and_roadmap.md` |

Other files:

| File | What it holds |
|---|---|
| `outputs/customer_scores_detail.csv` | Model rank, recency rank and two backup picks for every one-order customer |
| `outputs/campaigns/campaign_summary.csv` | The facts behind the four briefs |
| `outputs/extra_checks.csv` | Four checks: cohorts, baskets, loyalty points and returns |
| `outputs/segment_movement.csv` | How customers moved between segments in June |
| `outputs/key_numbers.csv` | Every headline number used in the documents |
| `outputs/figures/` | Charts |
| `models/` | The saved model and the next-category map |

## Why some good prospects are not in the week 1 list

5,002 good prospects are held back at random as a no-contact control group. In `customer_decisions.csv` the 4,079 of them with one order have the action "Hold out". The other 923 are repeat buyers, listed in `outputs/experiment/group_assignment.csv`. None of them appear in `activation_week1.csv`.

So please do not judge the ranking by the week 1 list alone, because half of the best prospects are missing from it on purpose. The full ranking is `repeat_probability_30d` in `customer_decisions.csv`.

## Which cells can be blank, and why

| Column | Blank when |
|---|---|
| `engagement_date`, `channel` | No message is planned: held back, left alone, waiting after a recent message, or not to be contacted |
| `campaign_id` | The customer is not eligible for a campaign now |
| `incentive` | No message is planned in week 1 |
| `suppression_reason` | The customer gets a message in week 1 |

- "No incentive" means a message with no discount. A blank means no message.
- For customers waiting for week 2, `engagement_date` is 2026-07-08. That date is provisional.
- `priority_score` is 0 for anyone who cannot be contacted. The probability still shows how likely they are to buy.
- `activation_week1.csv` also includes 922 repeat buyers. They are not in the decision file because they have more than one order.

## Known limits

- **No proof that messages work.** The only past campaign shows no clear effect. The model finds likely buyers, not people who respond to a message.
- **Week 1 is a small test.** It can only detect a lift of about 32% or more.
- **The model guesses too high for people who are browsing.** It expects 332 buyers in July, or about 302 if browsing stays as weak as it has been.
- **Some patterns look built in,** such as the hard stop at day 260. They must be measured again on real data.
- **Profit leaves out the cost of shipping, payment processing and handling returns,** which the data does not give.
- **Contact history is partly covered.** Anyone messaged in the last 7 days waits. 35 people in the week 1 list had the old welcome message 8 to 13 days before their July date. A shared limit across all campaigns needs the full send history.
- **Only week 1 of the test is built.** Weekly use needs a memory of past groups and messages.
- **Channel is a test idea.** Nothing in the data shows whether WhatsApp or email works better.
