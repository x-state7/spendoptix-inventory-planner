# Task 3 — Product recommendation (half-page note)

For the query **Hindi news, mobile, Uttar Pradesh, women aged 25–34, floor below ₹100 CPM**, SpendOptix should return a qualified shortlist rather than claim confirmed matches. Rank Dainik Bhaskar App first (Hindi news app, supplied ₹60 floor), followed by NDTV India (`ndtv.in`, Hindi mobile-web property, supplied ₹60 floor). Show the NDTV app (₹80) and Way2News (₹60) as conditional because app identity, Hindi-specific inventory and/or placement classification need confirmation. Dailyhunt (₹60) is conditional until a Hindi-specific mobile split is supplied. SarkariResult (₹60) is an adjacent option, not a strong general-news match.

Do not use JioHotstar mobile OTT because its supplied ₹218 floor exceeds the cap; exclude Netflix because India availability is unsupported. Exclude rows whose supplied language is Telugu, Marathi or Punjabi unless the publisher confirms the exact Hindi property/placement.

**No option is activation-ready yet.** The audience table gives separate gender and age percentages, not the joint share of women aged 25–34. The 38% female and 26% age 25–34 figures must not be multiplied. Uttar Pradesh reach, reporting period, sample size, measurement source and methodology are also missing. Income totals 101%; preserve the discrepancy and request publisher clarification.

Before activation, require publisher-confirmed Uttar Pradesh reach and women 25–34 joint reach, exact app/domain and mobile placement, language definition, current floor, reach period/methodology, authorised seller and deal path. The UI should label each option as candidate, conditional or excluded and make the reason visible.
