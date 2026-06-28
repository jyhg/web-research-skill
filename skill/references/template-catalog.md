# Template Catalog

Choose the smallest template that answers the user request. Combine templates only when the report needs multiple lenses.

## Scenario Defaults

| User goal | Default templates | Deliverable |
| --- | --- | --- |
| 网站调研 / website research | `quick-screen` -> `deep-dive` | Evidence-based research report |
| 增长拆解 / growth teardown | `deep-dive` -> `seo-pseo` -> `cold-start` | Demand, traffic, loop, and funnel analysis |
| 本地化复刻 / market replication | `localization-replication` -> `localized-keywords` -> `risk-audit` | Localized MVP and validation plan |
| 内容写作 / article or knowledge card | `lcme-one-page` -> `obsidian-card` | Article draft and Obsidian case card |
| 建站计划 / build plan | `build-plan` -> `copyability-score` -> `risk-audit` | 7-day validation and 30-day execution plan |

## Template Aliases

| Template ID | 中文别名 | English alias |
| --- | --- | --- |
| `deep-dive` | 深度拆站 | full teardown |
| `lcme-one-page` | 良辰美一页拆解 | concise article teardown |
| `quick-screen` | 快速筛站 | quick screen |
| `seo-pseo` | SEO/pSEO 拆解 | SEO and programmatic pages |
| `cold-start` | 冷启动获客拆解 | cold start |
| `imitation-guide` | 合法复刻指南 | non-infringing imitation guide |
| `localization-replication` | 本地化复刻 | localization replication |
| `business-pricing` | 商业模式与定价 | business and pricing |
| `competitor-compare` | 竞品对比 | competitor comparison |
| `risk-audit` | 风险审计 | risk audit |
| `build-plan` | 30 天建站计划 | build plan |
| `copyability-score` | 可模仿性评分 | copyability score |
| `obsidian-card` | Obsidian 案例卡 | Obsidian card |
| `market-priority` | 多市场优先级 | market priority |
| `localized-keywords` | 本地关键词语料 | localized keywords |

## Minimum Evidence Sets

- `quick-screen`: homepage, pricing or signup path, sitemap or visible page count, domain/date clue, one traffic/keyword/platform signal, one trust/support/legal signal.
- `deep-dive`: homepage, main feature pages, pricing, Terms/Privacy/Support/Contact, sitemap/blog/tools/templates, domain/history clue, search/keyword clue, social/platform/community clue, competitor or alternative clue.
- `seo-pseo`: sitemap or crawled page samples, URL pattern samples, title/H1/H2/FAQ samples, keyword intent examples, internal-link examples, indexability clues.
- `localization-replication`: original-market evidence, target-market keyword or user-language clues, local channels, payment/pricing expectations, trust/compliance constraints, validation gaps.
- `build-plan`: research summary, user/resource constraints, first target segment, first page/function, first channel, metrics, stop conditions.

## Growth Loop and Funnel Table

Use this table in growth teardowns:

| Stage | What happens | Evidence | Strength | Bottleneck | Experiment |
| --- | --- | --- | --- | --- | --- |
| Acquisition | How users arrive | | | | |
| Activation | First useful action or aha moment | | | | |
| Conversion | Signup, payment, lead, download, or ad click | | | | |
| Retention | Why users return or continue paying | | | | |
| Referral | Sharing, public pages, UGC, backlinks, embeds | | | | |

## 1. `deep-dive` - Full Website Teardown

Use for first-time research of a target website.

Required inputs: target URL, optional site name, category, research goal, known data.

Output:

1. One-sentence conclusion: what the site really is, what demand/traffic/channel it captures, and the best learning point.
2. Fact checklist: function, users, pages, pricing, team/entity/social/community, domain/history clues, traffic/keywords/backlinks/platform data, each with source or `unconfirmed`.
3. 5W2H: What, Who, When, Where, Why, How, How much.
4. Demand analysis: user task, emotion, identity, timing, trend, alternatives, friction removed, global vs local demand.
5. Page structure: hero, CTA, navigation, pricing, FAQ, Terms, Privacy, Support, Contact, sitemap, blog, tools, templates, use cases, locales.
6. Traffic structure: SEO, social, platforms, product-led sharing, parent traffic, main engine, helper channels, fake signals.
7. Business model: revenue model, free entry, paid point, pricing type, gross margin pressure, retention reason.
8. Risks and non-copyable parts: legal, copyright, platform, gray use, SEO, payment, timing, luck, legacy audience, vanity metrics.
9. Replicable SOP: MVP, first week, first month, first three months, pages, keywords, channels, content, feedback loop, anti-copying boundaries, localization changes.
10. Final assets: 3 mechanisms to learn, 3 risky moves to avoid, 10 experiments, `Fact / Inference / Hypothesis / Action` table, `Mechanism / Local variable / Hypothesis` table.

## 1A. `lcme-one-page` - Concise Article-Style Teardown

Use for quick article drafts in a "conclusion -> evidence -> replicability" style.

Output:

1. Title: "A {type} site reached {traffic/revenue} in {time}: what did it actually do right?"
2. Lead conclusion: not what it appears to be, but what really drives growth/revenue.
3. Public signal table: domain age, visits, growth, entity, page count, price, channels; mark fact/inference/unconfirmed.
4. 5W2H.
5. Site structure: home, tool pages, content pages, profile pages, long-tail pages, subdomains, sitemap, ads/tracking scripts.
6. Traffic judgment with evidence strength.
7. Problem solved: pain, scenario, one-time vs repeat demand.
8. Monetization model.
9. Growth loop.
10. Trust and risk.
11. What builders can learn.
12. Replication checklist in 5-8 steps.
13. "If I built it" plan.
14. One-sentence hard judgment.
15. Obsidian nodes.

## 2. `quick-screen` - 30-Minute Site Screening

Use for deciding whether a new domain or batch candidate deserves deeper work.

Output:

1. Verdict: deep-dive / watch / skip, with up to 5 reasons.
2. Three core judgments: real demand, real traffic, real business.
3. Evidence checks: domain age, page count, sitemap, keywords, backlinks, social/community, pricing, payment/signup, reviews.
4. Red flags: high traffic weak pages, no conversion path, keyword-product mismatch, legal risk, no credible entity/support, no return reason.
5. Next step: top 5 facts to check if deep-diving, top 3 minimum experiments if replicating.

## 3. `seo-pseo` - SEO and Programmatic Page Analysis

Use for tool sites, content sites, long-tail sites, directories, templates, and multilingual sites.

Output:

1. SEO growth judgment: brand, function, problem, alternative, template, directory, or multilingual long-tail.
2. Page asset inventory: home, tools, templates, blog/guides, use cases, comparisons, alternatives, directories, locales, programmatic detail pages.
3. Keyword intent layers: informational, tool/action, commercial, alternative, urgent.
4. Page template reverse engineering: title formulas, H1/H2, hero promise, input/tool area, examples/defaults, FAQ, internal links, CTA, schema possibilities.
5. pSEO opportunity: repeated page type, variables, data source, true-demand pages vs thin pages, 20/100/1000-page topic ideas.
6. Risks: low-quality bulk pages, AI sameness, scraping/copyright, indexed-but-no-conversion, search policy changes.
7. Action list: 10 keywords, 10 page titles, 5 internal link clusters, 3 first tool pages.

## 4. `cold-start` - Cold Start and Acquisition Path

Use when analyzing why a new site grew quickly.

Output: first traffic engine, users' original behavior, propagation chain, conversion chain, first day/week/month/three-month replication plan, one-sentence cold-start principle.

## 5. `imitation-guide` - Legal Product and Page Learning

Use to learn page expression and conversion structure without copying.

Rules: do not copy brand, copy, visual assets, code, images, trademarks, proprietary names, or protected expression. Use sensitive demographic/cultural differences only as hypotheses or inclusive design checks.

Output:

1. Persuasion order.
2. Borrowable structure: navigation, hero, features, use cases, proof, FAQ, pricing, footer trust.
3. Non-copyable content.
4. Rewrite for the user's product: 3 positions, 5 H1s, 5 CTAs, 8 feature module titles, 10 FAQs, homepage information architecture, localization copy strategy.
5. Localization fit checklist: region, language, religion, gender/age, culture/subculture, online/offline, professional identity, industry.
6. Reverse check: independent product, clear problem, own users/scenes/evidence, respectful local market.

## 5A. `localization-replication` - Cross-Market Replication

Use when moving a website mechanism to another country, language, group, industry, or subculture.

Start by labeling facts, inferences, and validation hypotheses.

Output:

1. Universal mechanism vs local variables vs non-transferable parts.
2. Target-market persona matrix with evidence labels: region, language, age, gender-related scenes, religion/values, culture/subculture, profession, industry, online/offline touchpoints, purchasing power, concerns, trust triggers.
3. Demand rewrite: local searches, questions, complaints, comparisons, and framing.
4. Page/copy localization: H1/H2, CTA, examples, images, cases, currency, units, holidays, proof, FAQ, words/images/scenes to avoid.
5. Channel localization.
6. Pricing and payment localization.
7. Trust and compliance localization.
8. MVP adaptation.
9. Seven-day validation plan.
10. Table: original practice, learnable mechanism, target-market rewrite, evidence level, validation action, risk.

## 6. `business-pricing` - Business Model and Pricing

Use to judge whether traffic can become money.

Output: what it sells, pricing structure, payment reason, cost structure, growth/revenue fit, recommended entry pricing, free boundary, paid boundary, first paid experiment.

## 7. `competitor-compare` - Competitive Opportunity Map

Use for 3-5 competitors.

Output: comparison table, market gaps, how to avoid direct competition, entry plan, first tool/page, first 20 keywords, first 10 content titles, first paid feature, first personas, first localized trust assets, recommended wedge, 90-day validation roadmap.

## 8. `risk-audit` - Risk Audit

Use to avoid being fooled by surface growth.

Output:

1. Risk rating and largest risk.
2. Legal/platform risks: copyright, likeness/voice/trademark, ToS, scraping, privacy, payment/tax, minors, gender, religion, ethnicity, region, employment, finance, medical, education, ad law, consumer protection, cross-border data, content moderation, industry qualification.
3. SEO risks.
4. Product risks.
5. Brand/trust risks.
6. Replication risks and safer alternatives.

## 9. `build-plan` - From Teardown to Site Plan

Use after research to plan the user's MVP.

Output: non-copyable parts, learnable mechanisms, localized rewrites, MVP statement, page list, feature priority, data/source needs, content production plan, first SEO pages, technical/no-code implementation options, first function/page/CTA/paid point/channel, analytics events, launch acceptance checklist, 7-day validation, 30-day plan, metrics, stop conditions.

## 9A. `copyability-score` - Copyability Score

Use to stop impulse copying after seeing a breakout case.

Score 0-3 for: demand reality, traffic explainability, business feasibility, replication feasibility, localization fit. Apply risk deductions. Output total score, 7-day MVP decision, smallest imitable action, largest non-copyable factor, key localization hypothesis, three stop conditions.

## 10. `obsidian-card` - Obsidian Case Card

Use to convert research notes into Markdown knowledge cards.

Output frontmatter plus sections: one-sentence conclusion, facts, inferences, demand, traffic, page structure, business model, risk, replicable actions, next experiment, related links.

## 11. `market-priority` - Multi-Market Priority Matrix

Use when the same mechanism may enter multiple markets.

Score each candidate market 0-3 for demand strength, search opportunity, reachable channels, cultural adaptation difficulty, compliance risk, payment feasibility, competition, replication cost. Output priorities, why, first-market entry strategy, evidence gaps.

## 12. `localized-keywords` - Local Keywords and Cultural Language Collection

Use before entering a market to avoid direct translation and imagined user language.

Output: user-language hypotheses, keyword matrix in local language, cultural/subcultural language, religion/gender/age/region sensitivity checks, page rewrite ideas, validation actions.

## Variable Bank

Fill only variables relevant to the selected template:

```text
target_url =
site_name =
product_category =
target_user =
country_language =
region_city =
religion_or_value_sensitivities =
gender_related_scenes =
age_range =
culture_or_subculture =
online_touchpoints =
offline_touchpoints =
professional_identity =
industry =
local_payment =
local_law_or_compliance =
known_traffic =
known_revenue =
main_keywords =
competitor_urls =
my_product_direction =
resource_constraints =
learning_goal =
```

## Minimal Workflow

1. Screen with `quick-screen`.
2. Deep-dive worthwhile sites with `deep-dive`.
3. Add `seo-pseo` when search is important.
4. Add `cold-start` for fast-growing new sites.
5. Use `imitation-guide` before borrowing page structure.
6. Use `localization-replication` for cross-market adaptation.
7. Use `market-priority` when multiple markets are possible.
8. Use `localized-keywords` after choosing a market.
9. Use `build-plan` before building.
10. Store the result with `obsidian-card`.
