# Report Standards

## Default Report Header

```markdown
# {site_name} 网站调研报告

- 研究日期：
- 目标 URL：
- 使用模板：
- 研究目标：
- 目标市场：
- 证据范围：
```

## Claim Labels

Use these labels consistently:

- `Fact`: directly observed in a cited public source.
- `Inference`: reasoned from public signals but not directly confirmed.
- `Hypothesis`: plausible but needs keyword data, user interviews, community observation, or an experiment.
- `Action`: practical next step or experiment.

## Evidence Strength

When judging traffic, demand, revenue, or localization, mark strength:

- `Strong`: multiple independent public signals agree.
- `Medium`: one credible public source plus consistent site evidence.
- `Weak`: visible clues only.
- `Unknown`: no reliable evidence.

## Standard Tables

### Facts / Inferences / Actions

| Item | Type | Evidence | Evidence strength | Confidence | Validation needed | Implication |
| --- | --- | --- | --- | --- | --- | --- |

Use only `Fact`, `Inference`, `Hypothesis`, or `Action` in the Type column.

## Evidence Thresholds

- Traffic, revenue, and growth: cite source type, access date, metric definition, and whether there are 0, 1, or 2+ independent signals. Treat third-party estimates as estimates.
- Market demand: combine at least one search/community/platform signal with page/product evidence, or mark the conclusion as a hypothesis.
- Legal, compliance, medical, financial, education, employment, minors, privacy, and platform-policy claims: mark as risk analysis, not professional advice, unless citing authoritative current sources.
- Conflicting evidence: list source A vs source B, explain what changed or what remains unknown, and avoid false precision.
- Missing evidence: write `unconfirmed` or `needs validation`, then provide the smallest validation action.

### Mechanism / Local Variable / Validation Hypothesis

| Learnable mechanism | Local variable | Validation hypothesis | How to validate | Risk |
| --- | --- | --- | --- | --- |

### Copyability Score

| Dimension | Score 0-3 | Evidence | Risk deduction |
| --- | ---: | --- | ---: |
| Demand reality | | | |
| Traffic explainability | | | |
| Business feasibility | | | |
| Replication feasibility | | | |
| Localization fit | | | |

### Growth Loop / Funnel

| Stage | What happens | Evidence | Strength | Bottleneck | Experiment |
| --- | --- | --- | --- | --- | --- |
| Acquisition | | | | | |
| Activation | | | | | |
| Conversion | | | | | |
| Retention | | | | | |
| Referral | | | | | |

### Build Plan Acceptance

| Area | Required output | Done |
| --- | --- | --- |
| Pages | First page list and purpose | |
| Features | Must-have / should-have / later | |
| Data | Data source or manual input plan | |
| Content | First keyword and content batch | |
| Implementation | Code/no-code/tooling option | |
| Metrics | Events, goals, and dashboard needs | |
| Launch | Acceptance checklist | |
| Validation | 7-day validation plan | |
| Execution | 30-day plan | |
| Stop | Stop, pivot, or continue conditions | |

## Source Handling

- Include URLs or local filenames next to important claims.
- Mention the access date for volatile data such as pricing, traffic estimates, ranking, app-store status, and search results.
- If using tools such as Similarweb, Ahrefs, Semrush, query.domains, WHOIS, App Store, Product Hunt, GitHub, Reddit, X, or Chrome Web Store, name the source and date.
- Do not cite unsupported model memory as a source.

## Safe Imitation Boundary

Allowed:

- Demand mechanism.
- Page information architecture.
- Conversion sequence.
- Trust-building pattern.
- Keyword category.
- Pricing model concept.
- Distribution motion.

Not allowed:

- Brand names, logos, trademarks, or confusingly similar names.
- Exact copy, slogans, distinctive phrasing, or protected creative expression.
- Screenshots, images, videos, icons, fonts, datasets, code, or user content without rights.
- False claims about customers, revenue, traffic, awards, security, compliance, or local presence.

## Localization and Sensitive Context

- Treat country, language, religion, gender, age, ethnicity, region, profession, culture/subculture, and industry as research dimensions, not stereotypes.
- Recommend inclusive alternatives when a phrase, image, symbol, joke, holiday, color, or scene may be sensitive.
- For minors, medical, finance, employment, education, dating, religious, political, biometric, or generated-content use cases, explicitly flag compliance and safety review needs.
- For local market claims, prefer: `public fact`, `observable clue`, `hypothesis`, or `needs local validation`.

## Final Quality Checklist

Before finalizing, check:

- The report answers the user's business question, not just describes the site.
- Facts and guesses are separated.
- Every major growth claim has evidence or is marked unconfirmed.
- The report identifies what not to copy.
- The recommended experiments can be run in 7-30 days.
- Localization claims include validation actions.
- Risks and stop conditions are explicit.
