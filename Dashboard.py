import streamlit as st

from core.analysis import key_figures, median_by, ratio_senior_junior
from core.charts import euros, median_bar
from core.population import EXPERIENCE_BANDS
from ui_common import WARNING, core_filters, get_chain, population_caption

st.set_page_config(page_title="Developer salaries in France 2026", layout="wide")

pop, min_count = core_filters()
figures = key_figures(pop)
ratio = ratio_senior_junior(pop)

st.title("Developer salaries in France in 2026")
st.markdown(
    f"**For Apec: in France, experience is what changes a developer's pay the most. "
    f"The median pay is {ratio:.1f} times higher after 20 years of experience than at the start of a career.**"
)

col1, col2, col3 = st.columns(3)
col1.metric("Median yearly pay", euros(figures["median"]))
col2.metric("Half of respondents earn between", f"{euros(figures['q1'])} and {euros(figures['q3'])}")
col3.metric("Respondents", figures["respondents"])

table = median_by(pop, "experience", min_count, order=EXPERIENCE_BANDS)
st.plotly_chart(
    median_bar(table, "experience", "Median pay rises with every experience band", highlight=EXPERIENCE_BANDS[-1]),
    use_container_width=True,
)
population_caption(pop.dropna(subset=["experience"]), "who gave their experience")

st.info(
    "To go further: **Axis 1** (experience and role) and **Axis 2** (remote work and company), "
    "in the menu on the left."
)

with st.expander("How the population is built"):
    st.dataframe(get_chain(), hide_index=True)
    st.markdown(
        "Pay = total yearly compensation reported by the respondent (salary, bonuses, perks, before tax), in euros. "
        "We remove pay below €15,000 and above €300,000: these are most often typing mistakes "
        "(monthly pay, extra zeros). We use medians, which are less sensitive to extreme values than means."
    )
    st.caption(WARNING)
