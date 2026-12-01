# Technical architecture

## Principle

The analysis is separated from the interface:

- `core/` holds all the logic (data, population, calculations, charts). **No Streamlit import.**
- `ui_common.py`, `Dashboard.py` and `pages/` hold the Streamlit interface. They call `core/` and do no calculation themselves.

## Files

```
Dashboard.py                            main page (message for Apec)
pages/1_Axis_1_Experience_and_role.py   axis 1 (Fady)
pages/2_Axis_2_Remote_work_and_company.py  axis 2 (Cédric)
ui_common.py                            cache, common filters, population caption
core/data.py                            download and load the data
core/population.py                      population and grouping of the answers
core/analysis.py                        filters and calculations (medians, key figures)
core/charts.py                          Plotly charts
notebooks/                              explorations
docs/                                   population, screenshots
```

## Features and the functions that carry them

| Feature | File | Functions |
|---|---|---|
| Download and load the data | `core/data.py` | `download_raw`, `load_survey` |
| Build the population | `core/population.py` | `population_steps`, `population_chain`, `build_population` |
| Group the answers | `core/population.py` | `experience_band`, `work_setting_group`, `company_size_group`, `ROLE_GROUPS`, `INDUSTRY_GROUPS` |
| Filter | `core/analysis.py` | `apply_core_filters`, `filter_by` |
| Compute medians | `core/analysis.py` | `median_by`, `key_figures`, `ratio_senior_junior` |
| Draw charts | `core/charts.py` | `median_bar`, `salary_box` |
| Common filters and population under each figure | `ui_common.py` | `core_filters`, `population_caption` |
| Dashboard | `Dashboard.py` | whole page |
| Axis 1 | `pages/1_Axis_1_Experience_and_role.py` | whole page |
| Axis 2 | `pages/2_Axis_2_Remote_work_and_company.py` | whole page |

## Data flow

1. `download_raw` downloads `survey_results_public.csv` (2026) from the official Stack Overflow archive into `data/`, if it is not already there.
2. `load_survey` keeps the 13 useful columns and saves them in `data/survey_2026_slim.parquet`: later runs are fast.
3. `build_population` applies the population filters (France, employed, paid in euros, pay between €15,000 and €300,000) and adds the grouped columns (experience, work setting, company size, role, industry).
4. `core_filters` applies the common filters chosen in the sidebar.
5. Each page applies its own filters (`filter_by`), computes its tables (`median_by`) and shows them (`median_bar`, `salary_box`), with the population as a caption (`population_caption`).

## Cache

In `ui_common.py`, with `@st.cache_data`:

- `get_survey`: the light raw data, loaded only once;
- `get_population`: the population;
- `get_chain`: the table of population steps.

Filters and charts are not cached: they are fast on 455 rows.

## Session data

In `st.session_state`:

- `core_codes_only` and `core_min_count`: the common filters. `core_filters` reads them again on every page, so they are **kept when you change page**;
- `axis1_roles`, `axis1_years`, `axis1_manager`: axis 1 filters;
- `axis2_experience`, `axis2_size`, `axis2_industry`: axis 2 filters.

## Reliability rule

`median_by` hides the median of a group with fewer than N respondents (N = 10 by default, adjustable in the sidebar).
