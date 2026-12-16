
import pandas as pd
import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="SpendOptix | Inventory Planner",
    page_icon="📊",
    layout="wide"
)

DATA_FILE = Path(__file__).with_name("candidates.csv")
EXCLUDED_FILE = Path(__file__).with_name("excluded.csv")

df = pd.read_csv(DATA_FILE)
excluded = pd.read_csv(EXCLUDED_FILE)

st.title("SpendOptix — Inventory Planner")
st.caption("Task 3 prototype · Example advertiser query")

# --------------------------------------------------
# 1. ADVERTISER BRIEF
# --------------------------------------------------

with st.container(border=True):
    st.subheader("Advertiser brief")

    c1, c2, c3, c4, c5 = st.columns(5)

    c1.metric("Content", "Hindi news")
    c2.metric("Device", "Mobile")
    c3.metric("Geography", "Uttar Pradesh")
    c4.metric("Audience", "Women 25–34")
    c5.metric("Max floor", "₹100 CPM")

# --------------------------------------------------
# 2. CAMPAIGN READINESS
# --------------------------------------------------

st.subheader("Campaign readiness")

with st.container(border=True):
    st.warning("NOT READY FOR ACTIVATION")

    st.write(
        f"{len(df)} preliminary inventory candidates have been identified. "
        "However, none can currently be confirmed as a campaign-ready match."
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Preliminary candidates", len(df))
    col2.metric("Activation-ready options", 0)
    col3.metric("Maximum floor", "₹100 CPM")

    st.caption(
        "The shortlist is based on supplied inventory records and audit findings. "
        "It is not a live availability or delivery forecast."
    )

# --------------------------------------------------
# 3. IMPORTANT DATA LIMITATIONS
# --------------------------------------------------

st.warning(
    "Important: The supplied dataset does not verify Uttar Pradesh coverage "
    "or the joint audience reach of women aged 25–34. "
    "Do not treat the shortlist as confirmed campaign-ready inventory."
)

with st.expander("Why is the campaign not activation-ready?", expanded=True):

    st.markdown("""
    **Geography limitation**

    Uttar Pradesh-specific reach and district/pincode coverage are not verified.

    **Audience limitation**

    Gender and age are supplied as separate marginal percentages.
    Female = 38% and age 25–34 = 26% do not establish the percentage
    of women aged 25–34.

    **Commercial limitation**

    Supplied floors, publisher availability and authorised seller/deal paths
    require confirmation.
    """)

# --------------------------------------------------
# 4. SHORTLIST
# --------------------------------------------------

st.subheader("Preliminary shortlist")

st.caption(
    "Ranked by content and device relevance, followed by the clarity "
    "of the supplied inventory record. Unverified reach is not used "
    "as a ranking advantage."
)

df["floor_cpm_inr"] = pd.to_numeric(
    df["floor_cpm_inr"],
    errors="coerce"
)

visible = df[df["floor_cpm_inr"] < 100].copy()
visible = visible.sort_values("rank")

for _, r in visible.iterrows():

    with st.container(border=True):

        left, right = st.columns([4, 1])

        with left:

            st.markdown(
                f"### {int(r['rank'])}. "
                f"{r['publisher']} · {r['property']}"
            )

            language = str(r["language"])

            # Preserve the supplied language value while showing
            # the audit finding separately for NDTV India.
            if int(r["source_row"]) == 10:
                st.write(
                    "**Language supplied:** English  | "
                    "**Audit finding:** ndtv.in is NDTV India's Hindi property"
                )
            else:
                st.write(
                    f"**Format:** {r['format']}  | "
                    f"**Language supplied:** {language}  | "
                    f"**Source row:** {int(r['source_row'])}"
                )

            if int(r["source_row"]) == 10:
                st.caption(
                    "Confirm the inventory's actual language classification "
                    "with the publisher. The supplied source value has not "
                    "been silently overwritten."
                )

            st.write(r["reason"])

            st.caption(
                "**What must be validated:** "
                + str(r["validation_needed"])
            )

        with right:

            st.metric(
                "Floor in source",
                f"₹{r['floor_cpm_inr']:.0f}"
            )

            st.write(r["product_status"])

# --------------------------------------------------
# 5. EXCLUDED INVENTORY
# --------------------------------------------------

st.subheader("Not shown as eligible")

st.caption(
    "These records are excluded from the current query because of "
    "floor, language, geography, availability or content-fit issues."
)

for _, r in excluded.iterrows():

    st.markdown(
        f"- **{r['publisher']} (Source row {int(r['source_row'])})** "
        f"— {r['reason']}"

 )

# --------------------------------------------------
# 6. AUDIENCE DATA LIMITATION
# --------------------------------------------------

st.subheader("Audience data limitation")

st.warning(
    "Exact women aged 25–34 reach is unavailable. "
    "Audience eligibility cannot be confirmed from the supplied data."
)

with st.expander("View audience data audit details", expanded=False):

    st.markdown("""
    The supplied gender and age figures are marginal percentages,
    not a joint distribution.

    - Female: 38%
    - Age 25–34: 26%

    These figures do not establish the share of women aged 25–34.

    Do not multiply the percentages unless the publisher supplies
    a validated joint distribution or documented methodology.

    **Additional missing information:**

    - Uttar Pradesh-specific audience coverage
    - Reporting period
    - Sample size
    - Measurement source
    - Audience estimation methodology

    **Income data issue:**

    Household-income segments total 101%.

    Preserve the original values and request publisher clarification.
    Do not change Value from 25% to 24%.
    """)

# --------------------------------------------------
# 7. DATA REQUIRED BEFORE ACTIVATION
# --------------------------------------------------

st.subheader("Data required before activation")

requirements = [
    (
        "Geography",
        "Uttar Pradesh-only reach, district/pincode coverage, "
        "reporting period and methodology."
    ),
    (
        "Audience",
        "Verified joint reach for women aged 25–34 in Uttar Pradesh, "
        "including sample size and measurement source."
    ),
    (
        "Inventory",
        "Exact app package/domain, mobile placement, ad format, "
        "and language of content versus audience targeting."
    ),
    (
        "Commercial",
        "Current floor, currency, deal type, authorised seller, "
        "and ads.txt/app-ads.txt and sellers.json path where applicable."
    ),
    (
        "Delivery",
        "Forecast impressions, frequency, viewability/measurement, "
        "exclusions and availability dates."
    )
]

for heading, description in requirements:

    with st.container(border=True):
        st.markdown(f"**{heading}**")
        st.write(description)

# --------------------------------------------------
# 8. PROTOTYPE SCOPE
# --------------------------------------------------

st.divider()

st.caption(
    "Prototype uses the supplied audit workbook values and audit findings. "
    "It does not connect to live publisher inventory, verify live deals, "
    "estimate audience size or activate campaigns."
)
