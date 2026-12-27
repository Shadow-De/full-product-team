# full-product-team

A Claude skill that takes a web, mobile or SaaS product from idea to launch and growth, working as a complete company team.

## Teams

| Team | Roles |
|---|---|
| Product | Product manager, researcher, analyst |
| Project management | Project manager, delivery lead |
| Design | UX, UI, content, accessibility |
| Engineering | Tech lead, senior, frontend, backend, mobile, data, AI |
| Quality and platform | QA, security, DevOps, reliability |
| Marketing | Positioning, content, SEO, paid ads, email |
| Sales and success | Sales, onboarding, support |
| Business | Legal, privacy, finance |

## How it works

Work moves through seven gates: Problem, Shape, Foundation, Build, Ready, Launch, Grow. Each gate has a lead team and a checklist, and an item counts only when evidence is written next to it. Three sizes (solo, startup, scale) keep the process in proportion.

For interface work it uses [pro-ui-ux](https://github.com/Shadow-De/pro-ui-ux) when that skill is installed, and has a short design section when it is not.

## Contents

```
full-product-team/
├── SKILL.md                  # Lead process, teams and gates
├── references/
│   ├── product-delivery.md   # Product and project management
│   ├── engineering.md        # Tech lead, developers, data, AI, design basics
│   ├── quality-platform.md   # QA, security, DevOps
│   ├── growth.md             # Marketing, sales, support
│   └── standards-2027.md     # Laws, store rules, technical standards
└── scripts/
    └── gates.py              # Creates and checks the project record
```

## Install

In Claude Code, copy the inner `full-product-team` folder to `~/.claude/skills/`. In the Claude app, upload that folder as a zip.

## Usage

> Use full-product-team to audit my app and tell me which stage it is at.

## Gate checker

Needs Python 3 and nothing else.

```bash
python full-product-team/scripts/gates.py init ./my-app --size solo
python full-product-team/scripts/gates.py status ./my-app
```

It checks that evidence is written down. It cannot tell whether the evidence is true.

## Limits

- Standards were checked on 27 December 2026. Laws and store rules change, so confirm anything close to a deadline.
- It is not legal or financial advice, and does not replace customer interviews or an independent security test.
- Early version, not yet run on a full project.

## License

MIT. See [LICENSE](LICENSE).
