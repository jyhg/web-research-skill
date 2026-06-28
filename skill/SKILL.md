---
name: web-research-skill
description: Website analysis and market research workflow for researching, decomposing, comparing, localizing, risk-auditing, and turning target websites into evidence-based reports, MVP plans, Obsidian case cards, SEO/pSEO plans, and non-infringing imitation guides. Use when the user asks to analyze a website, research competitors, study a SaaS/tool/content/SEO site, screen new domains, localize a growth mechanism to another market, or choose among website research prompt templates.
---

# Web Research Skill

Use this skill to turn one or more target websites into a sourced research report. Keep facts, inferences, hypotheses, and recommended actions separate.

## Primary Users

- Indie builders: find replicable website mechanisms and turn them into 7-30 day MVP experiments.
- Growth and SEO operators: explain traffic structure, pSEO assets, channels, loops, and conversion paths.
- Cross-market teams: adapt a mechanism to another language, country, culture, profession, industry, or online/offline context.
- Content researchers: produce concise website teardown articles and Obsidian case cards.
- Product/build teams: convert a researched case into a scoped site plan with pages, features, metrics, and stop conditions.

## Core Workflow

1. Clarify the target only when required: URL(s), research goal, target market, known traffic/revenue/keywords, and intended output.
2. Select the smallest template set. Read `references/template-catalog.md` when the user did not specify a template, asks to compare templates, or needs concrete template sections/checklists.
3. Gather evidence from public sources appropriate to the claim: website pages, sitemap, pricing, Terms, Privacy, Support, blog, social profiles, communities, app stores, GitHub, Product Hunt, search results, keyword tools, traffic estimators, WHOIS/domain history, and public reviews.
4. Mark every important claim as `Fact`, `Inference`, `Hypothesis`, or `Action`.
5. Produce the requested report using `references/report-standards.md`.
6. End with practical next steps: experiments, validation data to collect, risks to avoid, and stop conditions.

## Scenario Defaults

- Website research: `quick-screen` -> `deep-dive`.
- Growth/SEO teardown: `deep-dive` -> `seo-pseo` -> `cold-start`.
- Cross-market replication: `localization-replication` -> `localized-keywords` -> `risk-audit`.
- Article or knowledge-card output: `lcme-one-page` -> `obsidian-card`.
- Build execution plan: `build-plan` -> `copyability-score` -> `risk-audit`.

## Template Routing

Read `references/template-catalog.md` when choosing or filling a template.

- Use `deep-dive` for full first-pass website teardown.
- Use `lcme-one-page` for a concise article-style teardown in the "conclusion -> evidence -> replicability" style.
- Use `quick-screen` for 30-minute screening of new websites or batches.
- Use `seo-pseo` for SEO, long-tail, multilingual, and programmatic page analysis.
- Use `cold-start` for "how did this new site get initial traffic?" questions.
- Use `imitation-guide` for legal, non-copying page/product structure learning.
- Use `localization-replication` for cross-country, cross-language, demographic, cultural, religious, professional, industry, or online/offline adaptation.
- Use `business-pricing` for business model, pricing, cost, and monetization analysis.
- Use `competitor-compare` for 3-5 competitor opportunity mapping.
- Use `risk-audit` when growth may hide legal, platform, SEO, payment, trust, sensitive-user, or localization risk.
- Use `build-plan` to convert a research case into a 30-day MVP/site plan.
- Use `copyability-score` to score whether a case is worth imitating.
- Use `obsidian-card` to convert research into a Markdown knowledge card.
- Use `market-priority` to choose which country/language/industry/persona to enter first.
- Use `localized-keywords` to collect local keywords, user language, and cultural constraints before copying a mechanism.

## Evidence Rules

- Do not turn guesses into conclusions. Write `unconfirmed` or `needs validation` when evidence is absent.
- Prefer recent public evidence for traffic, pricing, product pages, search visibility, platform status, and legal/compliance claims.
- Cite sources with URLs or local filenames. For paywalled or tool-derived metrics, name the tool and date.
- For traffic, revenue, growth, legal/compliance, or market-demand conclusions, state the source type, access date, and number of independent signals. If sources conflict, show the conflict instead of averaging it away.
- Separate what the target site actually does from what a builder could learn.
- Learn mechanisms, not protected expression: never copy brand names, exact copy, visual assets, code, private data, screenshots, proprietary datasets, trademarks, or distinctive creative expression.
- Use only public, authorized sources. Do not bypass login, paywalls, access controls, robots/ToS restrictions, or rate limits. Do not bulk collect personal data, de-anonymize users, infer sensitive personal attributes, or present legal/medical/financial conclusions as professional advice.
- For religion, gender, age, ethnicity, region, profession, culture/subculture, and other sensitive contexts, use evidence to avoid harm and improve usefulness. Do not stereotype, discriminate, manipulate, or make illegal targeting recommendations.
- For cross-market recommendations, label every local-market claim as public fact, inference, or validation hypothesis.

## Useful Script

Use `scripts/web_research_template.py` from the skill directory to list templates or render a Markdown prompt skeleton:

```bash
python3 scripts/web_research_template.py list
python3 scripts/web_research_template.py render deep-dive --url https://example.com --site "Example" --market "US / English"
```

The script reads `scripts/templates.json`; update the JSON when adding new template modes.

## Output Contract

Default to Chinese unless the user requests another language.

Every report should include:

- Research date and target URL(s).
- One-sentence conclusion.
- Evidence summary with source labels.
- Demand, traffic, product/page, monetization, trust, and risk analysis when relevant.
- `Fact / Inference / Hypothesis / Action` table.
- `Reusable mechanism / Local variable / Validation hypothesis` table when replication or localization is involved.
- Executable experiments and stop conditions.

For detailed format guidance, read `references/report-standards.md`.

## Completion Criteria

- Each major conclusion is labeled as `Fact`, `Inference`, `Hypothesis`, or `Action`.
- Each growth claim has evidence strength: `Strong`, `Medium`, `Weak`, or `Unknown`.
- Each replication suggestion states both the learnable mechanism and what must not be copied.
- Each build plan includes page list, feature priority, first keyword/content set, implementation option, metrics, 7-day validation, 30-day plan, launch checklist, and stop conditions.
