# JioHotstar — Inventory Verification

**Source inventory row:** 1

**Sample record:** JioHotstar | Mobile OTT | App, OTT | Video | 330M | ₹218 | Hindi, English

## Verification objective

Determine whether the publisher operates an advertising business and whether the supplied mobile inventory classification, reach and floor CPM are supported.

## Sources examined

1. Official JioHotstar advertising platform:
https://ads.hotstar.com/

2. Third-party JioHotstar advertising cost coverage:
https://www.j91e.in/blog/jio-hotstar-ads-cost-2026

## Findings

The official advertising platform establishes that JioHotstar operates video and display advertising products and offers self-serve advertising capabilities.

The third-party cost coverage provides contextual information about platform-wide audience reach and separate mobile and CTV advertising costs.

However, neither source establishes that the supplied 330M figure represents unique mobile-only reach or that ₹218 is the official floor for this specific inventory record.

The row also uses overlapping labels, Mobile OTT and App/OTT, without a precise device-level definition.

## Field-level assessment

- Publisher identity: Confirmed.
- Advertising business: Confirmed.
- Video advertising product: Confirmed.
- Mobile-only reach of 330M: Unverified.
- ₹218 CPM: Unverified.
- Hindi/English classification: Needs definition.
- Exact authorized reseller: Not identified.
- Active DV360 deal: Not established.

## Final decision

Retain the row as a separate mobile app/OTT inventory record. Preserve the supplied reach and CPM but mark them unverified. Do not aggregate mobile and CTV reach without a cross-device deduplication methodology.

## Limitation

The sources reviewed do not provide a deal-specific seller ID, verified mobile-only audience report, reporting period or official commercial rate card for the supplied record.