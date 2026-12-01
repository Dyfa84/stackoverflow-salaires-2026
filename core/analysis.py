def apply_core_filters(pop, codes_main_job_only):
    if codes_main_job_only:
        return pop[pop["codes_main_job"]]
    return pop


def filter_by(pop, **choices):
    out = pop
    for column, values in choices.items():
        if values:
            out = out[out[column].isin(values)]
    return out


def median_by(pop, column, min_count, order=None):
    table = pop.groupby(column, observed=True)["salary"].agg(median="median", respondents="size")
    if order is not None:
        table = table.reindex([o for o in order if o in table.index])
    table["reliable"] = table["respondents"] >= min_count
    table.loc[~table["reliable"], "median"] = float("nan")
    return table.reset_index()


def key_figures(pop):
    return {
        "respondents": len(pop),
        "median": pop["salary"].median(),
        "q1": pop["salary"].quantile(0.25),
        "q3": pop["salary"].quantile(0.75),
    }


def ratio_senior_junior(pop):
    by_exp = pop.groupby("experience", observed=True)["salary"].median()
    return by_exp.iloc[-1] / by_exp.iloc[0]
