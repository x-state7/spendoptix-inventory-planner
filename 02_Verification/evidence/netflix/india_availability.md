# Netflix — Inventory Verification

**Source inventory row:** 5

**Sample record:** Netflix | CTV | CTV | Video | 30M | ₹650 | Hindi, English

## Verification objective

Determine whether the supplied Netflix CTV video inventory is available for programmatic advertising purchases in India.

## Sources examined

1. Netflix Advertising FAQ:
https://advertising.netflix.com/en-us/faqs

2. Netflix/Amazon Ads programmatic partnership:
https://about.netflix.com/en/news/amazon-ads-netflix-partner-offer-programmatic-buying-on-netflix-ads-plan

3. Netflix India advertising availability reporting:
https://www.telegraphindia.com/entertainment/netflix-plans-to-expand-ads-plan-to-15-new-countries-in-2027-india-not-on-list/cid/2160502

## Findings

Netflix operates an advertising-supported business in selected markets and has announced programmatic buying partnerships.

However, the supplied public research indicates that its advertising-supported plan was not available in India, and India was not included in the reported 2027 expansion markets.

The existence of Netflix advertising internationally does not establish that Indian CTV inventory can be purchased through DV360.

## Field-level assessment

- Publisher identity: Confirmed.
- International advertising business: Confirmed.
- India advertising availability: Not established; evidence indicates unavailable.
- Programmatic partnerships: Confirmed in selected markets.
- DV360 deal availability in India: Not confirmed.
- 30M reach: Unverified.
- ₹650 CPM: Unverified.
- Hindi/English targeting: Unverified for India inventory.

## Final decision

Do not treat the row as active India inventory. Retain it in the source dataset with a market-eligibility warning. Require an official India availability confirmation and authorized seller/deal ID before activation.

## Limitation

The reviewed sources do not provide a seller account ID, active DV360 deal ID, India-specific reach report or commercial rate card for this record.