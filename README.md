
# SpendOptix — Inventory Quality Audit and Planner Prototype

## Project Overview

This project was prepared as part of the SpendOptix Junior Product Manager assignment.

It covers three areas:

1. Inventory data-quality audit.
2. Publisher and inventory verification.
3. Product thinking and a Streamlit inventory planner prototype.

The objective is to demonstrate how an advertising inventory planner can identify potentially relevant inventory while making data limitations and verification requirements transparent.

## Repository Structure

- `01_Data/` — Raw inventory, cleaned inventory, data-quality audit and audience audit.
- `02_Verification/` — Verification matrix, research notes and publisher evidence.
- `03_Code/` — Supporting scripts, dependencies and Streamlit prototype.
- `04_Product_Thinking/` — Planner experience and product recommendation.
- `screenshots/` — Screenshots of the working prototype.
- `AI_USAGE.md` — AI assistance disclosure.

## Running the Prototype

Requirements: Python 3.10 or later.

```bash
cd 03_Code

python3 -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt

streamlit run product_prototype/app.py
```

Open the local URL printed in the terminal.

## Example Advertiser Brief

- Content: Hindi news
- Device: Mobile
- Geography: Uttar Pradesh
- Audience: Women aged 25–34
- Maximum floor: ₹100 CPM

## Important Limitations

The prototype uses the supplied assignment inventory and audit findings.

It does not connect to live publisher inventory, verify real-time deals, estimate actual audience size or activate campaigns.

Uttar Pradesh-specific reach and the joint audience share of women aged 25–34 are not established by the supplied data.

## Deliverables

- Raw and cleaned inventory data.
- Data-quality audit.
- Audience data limitation analysis.
- Publisher verification matrix and evidence.
- Streamlit inventory planner.
- Product experience and recommendation documentation.
- AI usage disclosure.
