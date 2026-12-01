# Population and analysis choices

## Population

| Step | Respondents |
|---|---|
| All 2026 respondents | 30,903 |
| Living in France | 794 |
| Employed (`Employment` = Employed) | 565 |
| Paid in euros (`Currency` = EUR) | 552 |
| Yearly pay between €15,000 and €300,000 | 455 |

The app recomputes this table (`population_chain`) on the dashboard.

## Why these choices

- **Employed only**: freelancers set their prices differently; it is not the same market as Apec's.
- **Pay in euros**: we use `Compensation` (the amount reported by the respondent), not `ConvertedCompYearly` (converted to US dollars), to talk in euros to a French sponsor. We keep only respondents who report in euros, so no conversion is needed.
- **Between €15,000 and €300,000**: below, it is most often a monthly pay typed instead of a yearly one; above, extra zeros. The French gross yearly minimum wage is about €21,000; €15,000 leaves room for part-time work.
- **Median** rather than mean: the pay distribution has a long tail on the right.
- **Groups with fewer than 10 respondents hidden**: a median on 5 people is not reliable.

## Grouping of the answers

- **Experience** (`WorkExp`, years): 0-2, 3-5, 6-10, 11-20, 21+.
- **Work setting** (`WorkSetting`, 5 answers): Remote becomes Full remote; In-person becomes Office; the two Hybrid answers and "Your choice" become Hybrid.
- **Company size** (`OrgSize`): under 100, 100 to 999, 1,000 and more.
- **Role** (`Role`, more than 30 answers): 9 groups, see `ROLE_GROUPS` in `core/population.py`.
- **Industry** (`Industry`): 9 groups, see `INDUSTRY_GROUPS`.

## No comparison with 2025

The app only uses 2026. A comparison with 2025 would need the questions and answers to be harmonised between the two years (some answers changed), which we did not do.

## Limitations

- Respondents are volunteers of an online survey: they are not all developers in France.
- Only 455 respondents: some groups are small, so n is always shown.
- Reported pay includes salary, bonuses and perks, before tax.
- These are simple comparisons: a gap between two groups can come from another difference (for example, full remote respondents have more experience).
