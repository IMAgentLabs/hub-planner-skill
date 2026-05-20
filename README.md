# Hub Planner Skill

Hub Planner is a shareable Hermes skill for planning SEO content hubs, topical authority silos, pillar/cornerstone pages, supporting articles, revenue pages, and internal-linking maps.

It is designed for content strategists, SEO operators, affiliate site builders, SaaS teams, local businesses, and product teams that need a practical hub blueprint instead of a generic keyword list.

## What It Helps You Create

- A clear hub strategy around one core topic or entity
- A cornerstone / pillar page brief
- Supporting article briefs mapped by search intent and funnel stage
- Revenue-page support plans for affiliate, product, SaaS, service, or lead-gen pages
- Internal linking rules between pillar, supporting, and revenue pages
- E-E-A-T and helpful-content requirements
- Publishing priorities and maintenance tasks

## Core Model

The skill uses a three-layer SEO hub model:

1. **Cornerstone / pillar page** — a broad, comprehensive overview of the topic.
2. **Supporting pages** — deeper pages that answer specific questions, problems, comparisons, and use cases.
3. **Revenue pages** — pages where conversion happens, such as product pages, service pages, reviews, comparisons, or buying guides.

Internal links connect all three layers so users and search engines can understand the topic hierarchy and the business path.

## Installation

Copy the skill folder into your Hermes skills directory:

```bash
mkdir -p ~/.hermes/skills/productivity
cp -R skills/productivity/hub-planner ~/.hermes/skills/productivity/
```

Depending on your Hermes profile setup, copy the folder into the active profile's skills directory.

Restart or start a new Hermes session so the skill loader can discover the new skill.

## Usage Examples

Ask Hermes something like:

```text
Use Hub Planner to create an SEO hub plan for "AI automation tools for small businesses".
```

```text
Plan a topical authority silo around "email marketing automation" with cornerstone, supporting articles, revenue pages, and internal links.
```

```text
Create a content hub for an affiliate site about productivity software. Include pillar page, P1/P2 supporting pages, E-E-A-T requirements, and publishing roadmap.
```

## Validation

Run the included validator from the repository root:

```bash
python3 scripts/validate_skill.py
```

The validator checks that the skill frontmatter exists, required metadata is present, and key sections are included.

## License

MIT
