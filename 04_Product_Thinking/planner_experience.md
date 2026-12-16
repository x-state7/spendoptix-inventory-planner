
# SpendOptix — Inventory Planner Experience

## 1. User Problem

Advertisers need to discover suitable publisher inventory using campaign requirements such as content category, device, geography, audience and CPM. However, inventory records may contain incorrect publisher classifications, incomplete audience data, unverified reach and unclear commercial availability.

A planner should not treat every matching row as verified inventory.

## 2. Proposed User Journey

1. Advertiser enters the campaign brief.
2. Planner interprets content, device, geography, audience and floor constraints.
3. Inventory records are checked against the brief.
4. Records are classified as preliminary candidates, conditional candidates or excluded.
5. The planner explains why each record was shortlisted or excluded.
6. The advertiser sees missing information and verification requirements.
7. Only records with sufficient publisher, audience, geography and commercial evidence can progress towards activation.

## 3. Example Campaign Brief

- Content: Hindi news
- Device: Mobile
- Geography: Uttar Pradesh
- Audience: Women aged 25–34
- Maximum floor: ₹100 CPM

## 4. Product Behaviour

The prototype returns six preliminary candidates and ten excluded records.

It does not claim that the six candidates are confirmed campaign-ready inventory. Uttar Pradesh-specific reach and the joint audience share of women aged 25–34 are not established by the supplied data.

The planner preserves supplied source values and displays conflicting or unverified information rather than silently changing it.

## 5. Key Product Principles

- Data transparency over assumed accuracy.
- Explainable inventory ranking.
- Explicit distinction between candidate and activation-ready inventory.
- No invented audience intersections.
- Publisher and placement verification before activation.
- Traceability to original inventory rows.

## 6. Future Product Improvements

- Live publisher inventory integrations.
- Verified geo and audience data feeds.
- Seller and deal verification.
- Reach and frequency forecasting.
- Budget and CPM optimisation.
- Campaign activation workflow with validation gates.
