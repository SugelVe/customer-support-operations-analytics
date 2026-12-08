# Customer Support Operations Analytics

An end-to-end business intelligence portfolio project analysing customer support operations using **MySQL 8.0**, **Python (Pandas)** and **Tableau Public**.

## Business objective

Analyse support tickets, agent activity, customer segments, service-level performance and customer satisfaction to identify operational trends and improvement opportunities.

## Project status

- [x] Phase 1: Synthetic dataset generated
- [ ] Phase 1: Data exploration and quality assessment
- [ ] Phase 2: MySQL database design and data loading
- [ ] Phase 3: SQL business analysis
- [ ] Phase 4: Tableau dashboards
- [ ] Phase 5: Business insights and recommendations
- [ ] Phase 6: Portfolio publication and presentation

## Technology stack

| Tool | Purpose |
|---|---|
| MySQL 8.0 | Relational database, data modelling and analytical SQL |
| Python / Pandas | Data exploration, validation and cleaning |
| Tableau Public | Interactive dashboards and data storytelling |
| Git / GitHub | Version control and project documentation |

## Dataset

The project uses fictional, synthetically generated data for a fictional company, GlobalSupport Solutions. The reporting period is 1 January–31 December 2026.

| File | Records | Description |
|---|---:|---|
| `data/tickets.csv` | 50,000 | Ticket lifecycle, channel, priority, response and resolution metrics |
| `data/interactions.csv` | 105,000 | Interaction history associated with tickets |
| `data/customers.csv` | 10,000 | Customer country, segment and signup details |
| `data/surveys.csv` | 20,000 | Customer satisfaction survey responses |
| `data/agents.csv` | 100 | Agent, team, hire date and shift details |

All data is fictional. No real customer or employee information is included.

## Repository structure

```text
customer-support-operations-analytics/
├── data/                 # Synthetic source CSV files
├── python/               # Exploration and cleaning scripts
├── sql/                  # MySQL schema, checks and analysis
├── tableau/              # Tableau workbook notes and screenshots
├── documentation/        # Data dictionary and business findings
├── README.md
└── .gitignore
```

## Key business questions

1. Which support channels generate the highest ticket volume?
2. What percentage of resolved tickets meet the defined SLA?
3. How do ticket volume and SLA performance change over time?
4. Which teams have the highest workload and average resolution time?
5. How does resolution time relate to customer satisfaction?
6. Which customer segments and countries generate the most support demand?

## Metric definition

For this training project, SLA achievement is calculated using:

`resolution_hours <= sla_target_hours`

This is a simplified training definition. Real organisations may define separate first-response and resolution SLAs. Open and in-progress tickets have no resolution time and should not be included in a resolved-ticket SLA denominator unless a different business rule is explicitly defined.

## Data quality notes

The source data intentionally includes issues for investigation:

- Blank customer email values.
- Inconsistent capitalization in some ticket channel and category labels.
- Missing first-response-time values.
- Open and in-progress tickets without resolution timestamps or resolution durations, by design.
- Survey feedback labels that may not always agree with the numerical CSAT score.

Do not silently overwrite the raw source files. Keep raw data unchanged and document cleaning decisions.

## How to run the Python exploration

Install dependencies:

```bash
python -m pip install pandas numpy
```

From the repository root:

```bash
python python/explore_data.py
```

## Tableau

The final dashboards will be published through Tableau Public. Tableau Public workbooks and published data are publicly accessible, so only use the fictional dataset in this repository.

## Disclaimer

This is an educational portfolio project using synthetic data. The company, customers, agents and operational records are fictional.
