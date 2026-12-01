import streamlit as st

from core.analysis import filter_by, median_by
from core.charts import median_bar, salary_box
from core.population import EXPERIENCE_BANDS
from ui_common import core_filters, population_caption

st.set_page_config(page_title="Axis 1: experience and role", layout="wide")
pop, min_count = core_filters()

st.title("Axis 1: experience and role")
st.markdown("How pay changes with experience, depending on the role and on managing people or not.")

st.sidebar.header("Axis 1 filters")
roles = sorted(pop["role_group"].unique())
chosen_roles = st.sidebar.multiselect("Roles", roles, key="axis1_roles", placeholder="All roles")
years = st.sidebar.slider("Years of experience", 0, 45, (0, 45), key="axis1_years")
manager = st.sidebar.radio("Management", ["All", "Managers", "Non-managers"], key="axis1_manager")

view = filter_by(pop, role_group=chosen_roles)
if years != (0, 45):
    view = view[view["WorkExp"].between(*years)]
if manager == "Managers":
    view = view[view["is_manager"]]
elif manager == "Non-managers":
    view = view[~view["is_manager"]]

if len(view) < min_count:
    st.warning(f"Only {len(view)} respondents with these filters: widen the selection.")
    st.stop()

left, right = st.columns(2)
with left:
    table = median_by(view, "experience", min_count, order=EXPERIENCE_BANDS)
    st.plotly_chart(median_bar(table, "experience", "Median pay by experience"), use_container_width=True)
    population_caption(view.dropna(subset=["experience"]), "who gave their experience")
with right:
    table_roles = median_by(view, "role_group", min_count)
    st.plotly_chart(median_bar(table_roles, "role_group", "Median pay by role", horizontal=True), use_container_width=True)
    population_caption(view)

st.plotly_chart(
    salary_box(view, "experience", EXPERIENCE_BANDS, "Spread of pay in each experience band"),
    use_container_width=True,
)
population_caption(view.dropna(subset=["experience"]), "who gave their experience")
st.caption("Boxes: the middle half of each group. The chart is cut above the top 5% of pay.")

with st.expander("Detailed table"):
    st.dataframe(median_by(view, ["experience", "role_group"], min_count), hide_index=True)
st.caption(f"Groups with fewer than {min_count} respondents are not shown.")
