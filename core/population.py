import numpy as np
import pandas as pd

YEAR = 2026
SALARY_MIN, SALARY_MAX = 15_000, 300_000

EXPERIENCE_BANDS = ["0-2 years", "3-5 years", "6-10 years", "11-20 years", "21+ years"]
WORK_SETTINGS = ["Office", "Hybrid", "Full remote"]
COMPANY_SIZES = ["Under 100", "100 to 999", "1,000 and more"]

ROLE_GROUPS = {
    "Developer, full-stack": "Full-stack dev",
    "Developer, back-end": "Back-end dev",
    "Developer, front-end": "Front-end dev",
    "Developer, desktop or enterprise applications": "Other dev",
    "Developer, embedded applications or devices": "Other dev",
    "Developer, mobile": "Other dev",
    "Developer, game or graphics": "Other dev",
    "Developer, QA or test": "Other dev",
    "Software engineer": "Other dev",
    "Architect, software or solutions": "Architect",
    "Engineering manager": "Manager / executive",
    "Senior executive (C-suite, VP, etc.)": "Manager / executive",
    "Project manager": "Manager / executive",
    "Product manager": "Manager / executive",
    "AI/ML engineer": "Data / AI",
    "Data engineer": "Data / AI",
    "Data scientist": "Data / AI",
    "Data or business analyst": "Data / AI",
    "DevOps engineer or professional": "DevOps / cloud / security",
    "Cloud infrastructure engineer": "DevOps / cloud / security",
    "Cybersecurity or InfoSec professional": "DevOps / cloud / security",
    "Site reliability engineer": "DevOps / cloud / security",
    "System administrator": "DevOps / cloud / security",
}

INDUSTRY_GROUPS = {
    "IT services, consulting, systems integration, or managed services": "IT services / consulting",
    "Software development": "Software publisher",
    "Banking/financial services": "Banking / finance",
    "Fintech": "Banking / finance",
    "Insurance": "Banking / finance",
    "Healthcare": "Healthcare",
    "Retail, e-commerce, or consumer services": "Retail / e-commerce",
    "Energy": "Energy / industry",
    "Manufacturing": "Energy / industry",
    "Scientific research": "Research / education",
    "Education": "Research / education",
    "Government": "Public sector",
}


def experience_band(years):
    return pd.cut(years, [-1, 2, 5, 10, 20, 100], labels=EXPERIENCE_BANDS)


def work_setting_group(answer):
    if answer == "Remote":
        return "Full remote"
    if answer == "In-person":
        return "Office"
    if isinstance(answer, str):
        return "Hybrid"
    return np.nan


def company_size_group(answer):
    if answer in ["Less than 20 employees", "20 to 99 employees"]:
        return "Under 100"
    if answer in ["100 to 499 employees", "500 to 999 employees"]:
        return "100 to 999"
    if answer in ["1,000 to 4,999 employees", "5,000 to 9,999 employees", "10,000 or more employees"]:
        return "1,000 and more"
    return np.nan


def population_steps(survey):
    in_france = survey["Country"] == "France"
    employed = in_france & (survey["Employment"] == "Employed")
    in_euros = employed & survey["Currency"].astype(str).str.startswith("EUR")
    with_salary = in_euros & survey["Compensation"].between(SALARY_MIN, SALARY_MAX)
    return {
        "All 2026 respondents": pd.Series(True, index=survey.index),
        "Living in France": in_france,
        "Employed": employed,
        "Paid in euros": in_euros,
        f"Yearly pay between €{SALARY_MIN:,} and €{SALARY_MAX:,}": with_salary,
    }


def population_chain(survey):
    steps = population_steps(survey)
    return pd.DataFrame({"step": list(steps), "respondents": [int(m.sum()) for m in steps.values()]})


def build_population(survey):
    mask = list(population_steps(survey).values())[-1]
    pop = survey[mask].copy()
    pop["salary"] = pop["Compensation"]
    pop["experience"] = experience_band(pop["WorkExp"])
    pop["work_setting"] = pd.Categorical(pop["WorkSetting"].map(work_setting_group), WORK_SETTINGS)
    pop["company_size"] = pd.Categorical(pop["OrgSize"].map(company_size_group), COMPANY_SIZES)
    pop["role_group"] = pop["Role"].map(ROLE_GROUPS).fillna("Other role")
    pop["industry_group"] = pop["Industry"].map(INDUSTRY_GROUPS).fillna("Other industry")
    pop["is_manager"] = pop["ICorPM"].isin(["People manager", "Both people manager and individual contributor"])
    pop["codes_main_job"] = pop["CodeMain"] == "I create code as a primary part of my job"
    return pop
