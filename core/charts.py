import plotly.express as px

GREY, ACCENT = "#B8B8B8", "#C2410C"


def euros(value):
    return f"€{value:,.0f}"


def median_bar(table, column, title, highlight=None, horizontal=False):
    data = table.dropna(subset=["median"]).copy()
    data["label"] = [f"{euros(m)}<br>n = {n}" for m, n in zip(data["median"], data["respondents"])]
    data["color"] = [ACCENT if v == highlight else GREY for v in data[column]]
    if horizontal:
        data = data.sort_values("median")
        fig = px.bar(data, x="median", y=column, text="label", orientation="h")
    else:
        fig = px.bar(data, x=column, y="median", text="label")
    fig.update_traces(marker_color=data["color"], textposition="outside", cliponaxis=False)
    fig.update_layout(
        title=title, title_x=0, plot_bgcolor="white", margin=dict(t=60, b=10, r=40),
        xaxis_title=None, yaxis_title=None, showlegend=False,
    )
    top = data["median"].max() * 1.25 if len(data) else 1
    axis = fig.update_xaxes if horizontal else fig.update_yaxes
    axis(tickprefix="€", separatethousands=True, gridcolor="#EEEEEE", range=[0, top])
    return fig


def salary_box(pop, column, order, title):
    data = pop[pop[column].notna()]
    fig = px.box(data, x=column, y="salary", category_orders={column: order}, points=False)
    fig.update_traces(marker_color=ACCENT, line_color=ACCENT)
    fig.update_layout(title=title, title_x=0, plot_bgcolor="white", xaxis_title=None, yaxis_title=None)
    fig.update_yaxes(tickprefix="€", separatethousands=True, gridcolor="#EEEEEE",
                     range=[0, data["salary"].quantile(0.95) * 1.3])
    return fig
