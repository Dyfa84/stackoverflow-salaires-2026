import streamlit as st

from core.analysis import filter_by, median_by
from core.charts import median_bar, salary_box
from core.population import COMPANY_SIZES, EXPERIENCE_BANDS, WORK_SETTINGS
from ui_common import core_filters, population_caption

st.set_page_config(page_title="Axis 2: remote work and company", layout="wide")
pop, min_count = core_filters()

st.title("Axis 2: remote work and company")
st.markdown("Pay depending on the work setting, the company size and the industry.")

st.sidebar.header("Axis 2 filters")
chosen_exp = st.sidebar.multiselect("Experience", EXPERIENCE_BANDS, key="axis2_experience", placeholder="All")
chosen_size = st.sidebar.multiselect("Company size", COMPANY_SIZES, key="axis2_size", placeholder="All")
industries = sorted(pop["industry_group"].unique())
chosen_industry = st.sidebar.multiselect("Industry", industries, key="axis2_industry", placeholder="All")

view = filter_by(
    pop, experience=chosen_exp, company_size=chosen_size, industry_group=chosen_industry,
)

if len(view) < min_count:
    st.warning(f"Only {len(view)} respondents with these filters: widen the selection.")
    st.stop()

work_table = median_by(view, "work_setting", min_count, order=WORK_SETTINGS)
shown_work_settings = work_table.loc[work_table["reliable"], "work_setting"]
work_view = view[view["work_setting"].isin(shown_work_settings)]

left, right = st.columns(2)
with left:
    st.plotly_chart(
        median_bar(work_table, "work_setting", "Median pay by work setting", highlight="Full remote"),
        width="stretch",
    )
    population_caption(work_view, "in the work setting groups shown")
with right:
    size_table = median_by(view, "company_size", min_count, order=COMPANY_SIZES)
    shown_sizes = size_table.loc[size_table["reliable"], "company_size"]
    st.plotly_chart(
        median_bar(size_table, "company_size", "Median pay by company size"),
        width="stretch",
    )
    population_caption(view[view["company_size"].isin(shown_sizes)], "in the company size groups shown")

industry_table = median_by(view, "industry_group", min_count)
shown_industries = industry_table.loc[industry_table["reliable"], "industry_group"]
st.plotly_chart(
    median_bar(
        industry_table, "industry_group", "Median pay by industry",
        highlight="IT services / consulting", horizontal=True,
    ),
    width="stretch",
)
population_caption(view[view["industry_group"].isin(shown_industries)], "in the industry groups shown")

if work_view.empty:
    st.info(f"Each work setting group has fewer than {min_count} respondents.")
else:
    st.plotly_chart(
        salary_box(work_view, "work_setting", WORK_SETTINGS, "Spread of pay by work setting"),
        width="stretch",
    )
    population_caption(work_view, "in the work setting groups shown")
    st.caption("Boxes show the middle half of each group. The vertical scale ends at 1.3 times the 95th percentile.")

st.markdown(
    "In the full sample, full remote respondents report a median of 12 years of experience, "
    "compared with 7 years for office respondents. Select one experience band to compare "
    "respondents with similar experience."
)
with st.expander("How work settings are grouped"):
    st.markdown(
        "The survey offers 5 answers. *Remote* becomes **Full remote**, *In-person* becomes **Office**. "
        "The two *Hybrid* answers and *Your choice* become **Hybrid**."
    )
st.caption(f"Groups shown have at least {min_count} respondents.")
