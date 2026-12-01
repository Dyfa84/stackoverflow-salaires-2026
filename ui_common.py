import streamlit as st

from core.analysis import apply_core_filters
from core.data import load_survey
from core.population import YEAR, build_population, population_chain

SOURCE = "Source: Stack Overflow Developer Survey 2026 (ODbL)."
WARNING = ("Respondents are volunteers who answered an online survey: "
           "these figures describe the respondents, not all developers in France.")


@st.cache_data(show_spinner="Loading the 2026 data…")
def get_survey():
    return load_survey()


@st.cache_data
def get_population():
    return build_population(get_survey())


@st.cache_data
def get_chain():
    return population_chain(get_survey())


def core_filters():
    st.sidebar.header("Common filters")
    codes_only = st.sidebar.toggle(
        "Only people whose main job is writing code",
        value=st.session_state.get("core_codes_only", False),
    )
    min_count = st.sidebar.slider(
        "Hide groups with fewer than N respondents", 5, 30,
        value=st.session_state.get("core_min_count", 10),
    )
    st.session_state["core_codes_only"] = codes_only
    st.session_state["core_min_count"] = min_count
    st.sidebar.caption(WARNING)
    return apply_core_filters(get_population(), codes_only), min_count


def population_caption(pop, extra=""):
    who = "Employed respondents living in France, paid in euros"
    if st.session_state.get("core_codes_only"):
        who += ", whose main job is writing code"
    if extra:
        who += f", {extra}"
    st.caption(f"Population: {who}. Year {YEAR}. n = {len(pop)} respondents. {SOURCE}")
