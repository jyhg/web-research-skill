# Web Research Skill

默认语言：中文。一个面向 Codex 的网站调研 skill，用于把目标网站拆成事实、推断、假设、风险和可执行实验。

## Quick Start

安装时使用 `skill/` 子目录作为 Codex skill 本体：

```bash
git clone git@github.com:jyhg/web-research-skill.git
cp -R web-research-skill/skill ~/.codex/skills/web-research-skill
```

从仓库根目录运行模板工具：

```bash
python3 skill/scripts/web_research_template.py list
python3 skill/scripts/web_research_template.py render deep-dive --url https://example.com --site Example
```

从已安装的 skill 目录运行模板工具：

```bash
cd ~/.codex/skills/web-research-skill
python3 scripts/web_research_template.py list
```

测试：

```bash
python3 -m pip install -r requirements-dev.txt
python3 -m pytest -q
```

Windows 可用 `py` 替代 `python3`。

## What It Does

- 网站调研：快速筛站、深度拆站、竞品对比。
- 增长拆解：SEO/pSEO、冷启动、流量结构、增长漏斗。
- 本地化复刻：跨国家、语言、文化、职业、行业和线上/线下场景适配。
- 建站计划：把案例转成 7 天验证、30 天执行、页面清单和停止条件。
- 风险审计：版权、平台、隐私、支付、SEO、敏感人群和行业合规风险。

## Template Table

| ID | 中文别名 | Use case |
| --- | --- | --- |
| `quick-screen` | 快速筛站 | Decide whether a site deserves deeper research |
| `deep-dive` | 深度拆站 | Full first-pass website teardown |
| `seo-pseo` | SEO/pSEO 拆解 | Search, long-tail, multilingual, programmatic pages |
| `cold-start` | 冷启动获客拆解 | Explain first traffic and acquisition path |
| `imitation-guide` | 合法复刻指南 | Learn structure without copying protected expression |
| `localization-replication` | 本地化复刻 | Adapt a mechanism to a new market |
| `build-plan` | 30 天建站计划 | Convert research into MVP execution |
| `risk-audit` | 风险审计 | Audit legal, platform, SEO, product, and trust risks |
| `competitor-compare` | 竞品对比 | Compare 3-5 competitors and find a wedge |
| `copyability-score` | 可模仿性评分 | Score whether a case is worth imitating |

完整列表以 `python3 skill/scripts/web_research_template.py list` 为准。

## Example Codex Prompt

```text
Use $web-research-skill to analyze https://example.com.
Goal: understand its SEO growth mechanism and produce a 30-day MVP plan.
Target market: US / English.
Templates: deep-dive + seo-pseo + build-plan.
```

## Notes

- 每个重要结论必须标注 `Fact`、`Inference`、`Hypothesis` 或 `Action`。
- 重大增长、收入、流量、合规判断需要来源类型、访问日期和证据强度。
- 只使用公开且授权的信息；不要绕过登录、付费墙、访问控制、robots/ToS 或速率限制。
- 不复制品牌、文案、代码、视觉资产、商标、私有数据或受保护素材。
- 医疗、金融、法律、教育、就业、未成年人、宗教、性别、族群等场景只做风险提示和验证建议，不提供专业确定性结论。

## Multilingual Summary

### 中文
**功能简介**：分析网站增长、SEO、本地化复刻、竞品和建站计划。  
**使用说明**：安装 `skill/` 到 Codex，调用 `$web-research-skill`，或运行 `python3 skill/scripts/web_research_template.py list` 查看模板。  
**注意点**：区分事实、推断、假设和行动；不要复制受保护内容；跨市场结论必须验证。

### English
**What it does**: Analyzes website growth, SEO, localization replication, competitors, and MVP build plans.  
**How to use**: Install `skill/` into Codex, invoke `$web-research-skill`, or run `python3 skill/scripts/web_research_template.py list` to view templates.  
**Notes**: Separate facts, inferences, hypotheses, and actions; do not copy protected content; validate cross-market claims.

### Español
**Qué hace**: Analiza crecimiento web, SEO, replicación localizada, competidores y planes MVP.  
**Cómo usarlo**: Instala `skill/` en Codex, invoca `$web-research-skill` o ejecuta `python3 skill/scripts/web_research_template.py list` para ver plantillas.  
**Notas**: Separa hechos, inferencias, hipótesis y acciones; no copies contenido protegido; valida conclusiones entre mercados.

### Français
**Fonction** : Analyse la croissance de sites, le SEO, la réplication localisée, les concurrents et les plans MVP.  
**Utilisation** : Installe `skill/` dans Codex, appelle `$web-research-skill` ou lance `python3 skill/scripts/web_research_template.py list` pour voir les modèles.  
**Attention** : Sépare faits, inférences, hypothèses et actions ; ne copie pas de contenu protégé ; valide les conclusions entre marchés.

### Deutsch
**Funktion**: Analysiert Website-Wachstum, SEO, Lokalisierung, Wettbewerber und MVP-Pläne.  
**Nutzung**: Installiere `skill/` in Codex, rufe `$web-research-skill` auf oder nutze `python3 skill/scripts/web_research_template.py list` für Vorlagen.  
**Hinweise**: Trenne Fakten, Schlussfolgerungen, Hypothesen und Aktionen; kopiere keine geschützten Inhalte; validiere Aussagen für neue Märkte.

### Português
**Função**: Analisa crescimento de sites, SEO, replicação localizada, concorrentes e planos de MVP.  
**Como usar**: Instale `skill/` no Codex, chame `$web-research-skill` ou execute `python3 skill/scripts/web_research_template.py list` para ver modelos.  
**Notas**: Separe fatos, inferências, hipóteses e ações; não copie conteúdo protegido; valide conclusões entre mercados.

### 日本語
**機能**: Web成長、SEO、ローカライズ複製、競合、MVP計画を分析します。  
**使い方**: `skill/` を Codex にインストールし、`$web-research-skill` を呼び出すか、`python3 skill/scripts/web_research_template.py list` でテンプレートを確認します。  
**注意**: 事実、推論、仮説、行動を分けること。保護された内容をコピーしないこと。市場横断の判断は検証すること。

### 한국어
**기능**: 웹사이트 성장, SEO, 현지화 복제, 경쟁사, MVP 계획을 분석합니다.  
**사용법**: `skill/`을 Codex에 설치하고 `$web-research-skill`을 호출하거나 `python3 skill/scripts/web_research_template.py list`로 템플릿을 확인합니다.  
**주의**: 사실, 추론, 가설, 행동을 구분하세요. 보호 콘텐츠를 복사하지 마세요. 시장 간 판단은 검증하세요.

### العربية
**الوظيفة**: يحلل نمو المواقع وSEO والنسخ المحلي والمنافسين وخطط MVP.  
**طريقة الاستخدام**: ثبّت `skill/` في Codex، واستدع `$web-research-skill` أو شغّل `python3 skill/scripts/web_research_template.py list` لعرض القوالب.  
**ملاحظات**: افصل بين الحقائق والاستنتاجات والفرضيات والإجراءات؛ لا تنسخ محتوى محميا؛ تحقق من الأحكام بين الأسواق.

### Русский
**Что делает**: Анализирует рост сайтов, SEO, локализацию, конкурентов и MVP-планы.  
**Как использовать**: Установите `skill/` в Codex, вызовите `$web-research-skill` или выполните `python3 skill/scripts/web_research_template.py list` для списка шаблонов.  
**Важно**: Разделяйте факты, выводы, гипотезы и действия; не копируйте защищенный контент; проверяйте выводы для новых рынков.

### हिन्दी
**कार्य**: वेबसाइट ग्रोथ, SEO, स्थानीयकरण, प्रतिस्पर्धी और MVP योजना का विश्लेषण करता है।  
**उपयोग**: `skill/` को Codex में इंस्टॉल करें, `$web-research-skill` चलाएं, या टेम्पलेट देखने के लिए `python3 skill/scripts/web_research_template.py list` चलाएं।  
**ध्यान दें**: तथ्य, अनुमान, परिकल्पना और कार्रवाई अलग रखें; संरक्षित सामग्री न कॉपी करें; नए बाजारों के निष्कर्ष सत्यापित करें।

## License

MIT
