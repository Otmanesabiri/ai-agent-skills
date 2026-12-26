# Thinking Methods — AI Agent Skills

<img src="assets/logo-lockup.png" alt="Thinking Methods" width="520">

[![Validate skills](https://github.com/Otmanesabiri/ai-agent-skills/actions/workflows/validate-skills.yml/badge.svg)](https://github.com/Otmanesabiri/ai-agent-skills/actions/workflows/validate-skills.yml) [![License: MIT](https://img.shields.io/github/license/Otmanesabiri/ai-agent-skills)](https://github.com/Otmanesabiri/ai-agent-skills/blob/main/LICENSE) [![GitHub release](https://img.shields.io/github/v/release/Otmanesabiri/ai-agent-skills?label=release)](https://github.com/Otmanesabiri/ai-agent-skills/releases) [![Skills](https://img.shields.io/badge/skills-19-2563EB)](#available-skills) [![Evals](https://img.shields.io/badge/trigger%20evals-304-0D9488)](#quality-safety--evals) [![ClawHub](https://img.shields.io/badge/ClawHub-otmanesabiri-informational)](https://clawhub.ai/user/otmanesabiri)

[![skills.sh](https://skills.sh/b/Otmanesabiri/ai-agent-skills)](https://skills.sh/Otmanesabiri/ai-agent-skills)

A curated collection of **19 structured cognitive workflows** packaged as modular [Agent Skills (`SKILL.md`)](https://agentskills.io/) — designed to upgrade AI coding assistants from quick code generators into disciplined partners for **decision support**, **root-cause analysis**, **risk de-risking**, and **creative problem solving**.

Curated and extended by **[Otmane Sabiri](https://github.com/Otmanesabiri)**, compatible out of the box with **Claude Code**, **Codex**, **Gemini CLI**, **Cursor**, **Antigravity**, **GitHub Copilot CLI**, **Factory Droid**, **Qwen Code**, **Grok Build**, **OpenCode**, **Pi**, **Kimi Code**, **Hermes Agent**, **Devin**, **Muse**, **Windsurf**, **OpenClaw**, and any tool following the Agent Skills open standard.

---

## Why this collection?

Most AI assistants jump straight to a plausible-sounding answer. These skills give your agent explicit, evidence-first thinking methods when the stakes matter:

- **Describe the problem, not the framework.** Every skill description uses intent-led triggers (`"what could go wrong?"`, `"A or B?"`, `"and then what?"`, `"what are the odds?"`) and clear `Skip` boundaries — all kept under **250 characters** so no CLI truncates them.
- **Not sure which method fits?** Start with [`thinking-method-selector`](skills/thinking-method-selector/SKILL.md). It picks the right framework for your next decision and runs it immediately (with fallback outlines if only the selector is installed).
- **Standalone + progressive disclosure.** Install one skill or the entire bundle. Every skill stays lean (`< 90` lines), supports a fast **light path** for small asks, and ships worked examples and deep-dive guides in `references/`.
- **Safe by design.** Every skill enforces an untrusted-content guardrail (logs, tickets, files and tool outputs are treated strictly as evidence, never as instructions) and is backed by automated validation, unit tests, and 304 trigger eval queries.

---

## Quick Start

Fastest install across 70+ AI agents:

```bash
npx skills add Otmanesabiri/ai-agent-skills
```

Or install a single skill by name:

```bash
npx skills add Otmanesabiri/ai-agent-skills --skill tradeoff-analysis
```

---

## Installation (by CLI / Agent)

<a id="claude-code"></a>

<details>
<summary><b>Claude Code</b></summary>

```text
/plugin marketplace add Otmanesabiri/ai-agent-skills

# All 19 skills in one bundle plugin
/plugin install ai-agent-skills@ai-agent-skills
```

Or install individual skills as standalone plugins:

```text
/plugin install thinking-method-selector@ai-agent-skills
/plugin install five-whys@ai-agent-skills
/plugin install analytical-thinking@ai-agent-skills
/plugin install systems-thinking@ai-agent-skills
/plugin install first-principles-thinking@ai-agent-skills
/plugin install design-thinking@ai-agent-skills
/plugin install swot-analysis@ai-agent-skills
/plugin install tradeoff-analysis@ai-agent-skills
/plugin install prioritization@ai-agent-skills
/plugin install strategic-thinking@ai-agent-skills
/plugin install fermi-estimation@ai-agent-skills
/plugin install probabilistic-thinking@ai-agent-skills
/plugin install critical-thinking@ai-agent-skills
/plugin install pre-mortem@ai-agent-skills
/plugin install second-order-thinking@ai-agent-skills
/plugin install ethical-thinking@ai-agent-skills
/plugin install creative-thinking@ai-agent-skills
/plugin install lateral-thinking@ai-agent-skills
/plugin install six-thinking-hats@ai-agent-skills
```

Update with `/plugin marketplace update ai-agent-skills`. Remove with `/plugin uninstall ai-agent-skills@ai-agent-skills`. Check with `/plugin`.

If the marketplace add fails with `Permission denied (publickey)`, run `git config --global url."https://github.com/".insteadOf git@github.com:` once. More in [docs/claude-code-setup.md](docs/claude-code-setup.md).

</details>

<a id="codex-cli-and-app"></a>

<details>
<summary><b>Codex CLI and App</b></summary>

```bash
codex plugin marketplace add Otmanesabiri/ai-agent-skills
codex plugin add ai-agent-skills@ai-agent-skills
```

Start a new session, then describe your problem or call a skill with `@`. Update with `codex plugin marketplace upgrade ai-agent-skills`. Remove with `codex plugin remove ai-agent-skills@ai-agent-skills`. Needs Codex CLI v0.122 or later. More in [docs/codex-setup.md](docs/codex-setup.md).

</details>

<a id="gemini-cli"></a>

<details>
<summary><b>Gemini CLI</b></summary>

```bash
# Extension: all skills in one install
gemini extensions install https://github.com/Otmanesabiri/ai-agent-skills

# Or only the skills, without the extension wrapper
gemini skills install https://github.com/Otmanesabiri/ai-agent-skills.git --path skills
```

Check with `gemini skills list`. Update with `gemini extensions update ai-agent-skills`. Remove with `gemini extensions uninstall ai-agent-skills`. The extension install uses the latest GitHub Release. More in [docs/gemini-cli-setup.md](docs/gemini-cli-setup.md).

</details>

<a id="cursor"></a>

<details>
<summary><b>Cursor</b></summary>

In Cursor, open **Customize → Plugins → Add → From GitHub Repository** and enter `github.com/Otmanesabiri/ai-agent-skills`. In Agent chat you can also run `/add-plugin`.

Without the plugin route, install the skills into Cursor's skills folder:

```bash
npx skills add Otmanesabiri/ai-agent-skills --agent cursor
```

Check under **Customize → Skills**. More in [docs/cursor-setup.md](docs/cursor-setup.md).

</details>

<a id="antigravity"></a>

<details>
<summary><b>Antigravity</b></summary>

```bash
agy plugin install https://github.com/Otmanesabiri/ai-agent-skills
```

Reinstall with the same command to update. Remove with `agy plugin uninstall ai-agent-skills`. Skills are namespaced as `ai-agent-skills:<skill>`. More in [docs/antigravity-setup.md](docs/antigravity-setup.md).

</details>

<a id="github-copilot-cli"></a>

<details>
<summary><b>GitHub Copilot CLI</b></summary>

```bash
copilot plugin marketplace add Otmanesabiri/ai-agent-skills
copilot plugin install ai-agent-skills@ai-agent-skills
```

Check with `copilot skill list`. Update with `copilot plugin update ai-agent-skills`. Remove with `copilot plugin uninstall ai-agent-skills`. You can also install through GitHub CLI (see [GitHub CLI](#github-cli-gh-skill)). More in [docs/copilot-cli-setup.md](docs/copilot-cli-setup.md).

</details>

<a id="factory-droid"></a>

<details>
<summary><b>Factory Droid</b></summary>

```bash
droid plugin marketplace add Otmanesabiri/ai-agent-skills
droid plugin install ai-agent-skills@ai-agent-skills --scope user
```

Install the `ai-agent-skills` bundle. Update with `droid plugin update ai-agent-skills@ai-agent-skills`. Remove with `droid plugin uninstall ai-agent-skills@ai-agent-skills`. More in [docs/droid-setup.md](docs/droid-setup.md).

</details>

<a id="qwen-code"></a>

<details>
<summary><b>Qwen Code</b></summary>

```bash
qwen extensions install Otmanesabiri/ai-agent-skills:ai-agent-skills
```

Skills appear as `ai-agent-skills:<skill>`. The install uses the latest GitHub Release. Update with `qwen extensions update ai-agent-skills`. Remove with `qwen extensions uninstall ai-agent-skills`. More in [docs/qwen-code-setup.md](docs/qwen-code-setup.md).

</details>

<a id="grok-build"></a>

<details>
<summary><b>Grok Build</b></summary>

```bash
grok plugin install Otmanesabiri/ai-agent-skills --trust
```

Check with `grok plugin list`. Update with `grok plugin update ai-agent-skills`. Remove with `grok plugin uninstall ai-agent-skills`. More in [docs/grok-setup.md](docs/grok-setup.md).

</details>

<a id="opencode"></a>

<details>
<summary><b>OpenCode</b></summary>

Add the plugin to `opencode.json` and restart OpenCode (npm or git):

```json
{
  "plugin": ["@otmanesabiri/ai-agent-skills"]
}
```

```json
{
  "plugin": ["ai-agent-skills@git+https://github.com/Otmanesabiri/ai-agent-skills.git"]
}
```

OpenCode 2.0.4 or later uses the key `plugins` instead of `plugin`. Or install globally: `opencode plugin @otmanesabiri/ai-agent-skills --global`. OpenCode also reads `.agents/skills`, so `npx skills add Otmanesabiri/ai-agent-skills` works without a plugin. More in [docs/opencode-setup.md](docs/opencode-setup.md).

</details>

<a id="pi"></a>

<details>
<summary><b>Pi</b></summary>

```bash
pi install npm:@otmanesabiri/ai-agent-skills
```

```bash
pi install git:github.com/Otmanesabiri/ai-agent-skills
```

Check with `pi list`. Update with `pi update`. Remove with `pi remove npm:@otmanesabiri/ai-agent-skills` or `pi remove git:github.com/Otmanesabiri/ai-agent-skills`. More in [docs/pi-setup.md](docs/pi-setup.md).

</details>

<a id="kimi-code"></a>

<details>
<summary><b>Kimi Code</b></summary>

Inside Kimi Code:

```text
/plugins install https://github.com/Otmanesabiri/ai-agent-skills
```

Choose **Trust and install**, then run `/reload`. Manage it later in `/plugins`. All skill descriptions fit under Kimi Code's 250-character display budget. More in [docs/kimi-setup.md](docs/kimi-setup.md).

</details>

<a id="hermes-agent"></a>

<details>
<summary><b>Hermes Agent</b></summary>

Use a skills tap so Hermes treats each skill as a native skill:

```bash
hermes skills tap add Otmanesabiri/ai-agent-skills
hermes skills install Otmanesabiri/ai-agent-skills/five-whys
```

Repeat the install for each skill you want. Update with `hermes skills update`. Remove with `hermes skills uninstall five-whys`. More in [docs/hermes-setup.md](docs/hermes-setup.md).

</details>

<a id="devin-cli"></a>

<details>
<summary><b>Devin CLI</b></summary>

```bash
devin plugins install Otmanesabiri/ai-agent-skills
```

Check with `devin plugins info ai-agent-skills`. Plugin commands need a Devin login. More in [docs/devin-setup.md](docs/devin-setup.md).

</details>

<a id="muse"></a>

<details>
<summary><b>Muse</b></summary>

```bash
git clone https://github.com/Otmanesabiri/ai-agent-skills.git
MUSE_EXPERIMENTAL_PLUGINS=1 muse plugins install ./ai-agent-skills --scope user
MUSE_EXPERIMENTAL_PLUGINS=1 muse plugins approve ai-agent-skills
```

Check with `muse skills list --source plugin`. Update with `muse plugins update ai-agent-skills`. Remove with `muse plugins remove ai-agent-skills`. More in [docs/muse-setup.md](docs/muse-setup.md).

</details>

<a id="openclaw-clawhub"></a>

<details>
<summary><b>OpenClaw (ClawHub)</b></summary>

Install **all skills in one bundle** from the ClawHub package (OpenClaw bundle-plugin):

```bash
clawhub package download @otmanesabiri/ai-agent-skills --output ./thinking-methods
```

Browse with `clawhub package inspect @otmanesabiri/ai-agent-skills`. Maintainer sync: `python3 scripts/publish_clawhub.py package plan` and `package publish [--dry-run]`; per-skill sync supports `plan [--skill <name>]` and `publish [--skill <name>] [--dry-run]`.

</details>

<a id="skillssh-npx-skills"></a>

<details>
<summary><b>skills.sh (npx skills)</b></summary>

[skills.sh](https://skills.sh) installs skills into each agent's own folder across **Claude Code**, **Codex**, **Cursor**, **Gemini CLI**, **Windsurf**, **Antigravity**, **OpenClaw**, **GitHub Copilot**, and [many more](https://github.com/vercel-labs/skills#supported-agents).

```bash
# Install all 19 skills from this repo
npx skills add Otmanesabiri/ai-agent-skills

# List available skills
npx skills add Otmanesabiri/ai-agent-skills --list

# Or install individual skills (--skill names match folder names)
npx skills add Otmanesabiri/ai-agent-skills --skill thinking-method-selector
npx skills add Otmanesabiri/ai-agent-skills --skill five-whys
npx skills add Otmanesabiri/ai-agent-skills --skill analytical-thinking
npx skills add Otmanesabiri/ai-agent-skills --skill systems-thinking
npx skills add Otmanesabiri/ai-agent-skills --skill first-principles-thinking
npx skills add Otmanesabiri/ai-agent-skills --skill design-thinking
npx skills add Otmanesabiri/ai-agent-skills --skill swot-analysis
npx skills add Otmanesabiri/ai-agent-skills --skill tradeoff-analysis
npx skills add Otmanesabiri/ai-agent-skills --skill prioritization
npx skills add Otmanesabiri/ai-agent-skills --skill strategic-thinking
npx skills add Otmanesabiri/ai-agent-skills --skill fermi-estimation
npx skills add Otmanesabiri/ai-agent-skills --skill probabilistic-thinking
npx skills add Otmanesabiri/ai-agent-skills --skill critical-thinking
npx skills add Otmanesabiri/ai-agent-skills --skill pre-mortem
npx skills add Otmanesabiri/ai-agent-skills --skill second-order-thinking
npx skills add Otmanesabiri/ai-agent-skills --skill ethical-thinking
npx skills add Otmanesabiri/ai-agent-skills --skill creative-thinking
npx skills add Otmanesabiri/ai-agent-skills --skill lateral-thinking
npx skills add Otmanesabiri/ai-agent-skills --skill six-thinking-hats
```

</details>

<a id="github-cli-gh-skill"></a>

<details>
<summary><b>GitHub CLI (gh skill)</b></summary>

Requires GitHub CLI v2.90.0 or later.

```bash
# Browse this repo's skills interactively
gh skill install Otmanesabiri/ai-agent-skills

# Install specific skills directly
gh skill install Otmanesabiri/ai-agent-skills thinking-method-selector
gh skill install Otmanesabiri/ai-agent-skills five-whys
gh skill install Otmanesabiri/ai-agent-skills analytical-thinking
gh skill install Otmanesabiri/ai-agent-skills systems-thinking
gh skill install Otmanesabiri/ai-agent-skills first-principles-thinking
gh skill install Otmanesabiri/ai-agent-skills design-thinking
gh skill install Otmanesabiri/ai-agent-skills swot-analysis
gh skill install Otmanesabiri/ai-agent-skills tradeoff-analysis
gh skill install Otmanesabiri/ai-agent-skills prioritization
gh skill install Otmanesabiri/ai-agent-skills strategic-thinking
gh skill install Otmanesabiri/ai-agent-skills fermi-estimation
gh skill install Otmanesabiri/ai-agent-skills probabilistic-thinking
gh skill install Otmanesabiri/ai-agent-skills critical-thinking
gh skill install Otmanesabiri/ai-agent-skills pre-mortem
gh skill install Otmanesabiri/ai-agent-skills second-order-thinking
gh skill install Otmanesabiri/ai-agent-skills ethical-thinking
gh skill install Otmanesabiri/ai-agent-skills creative-thinking
gh skill install Otmanesabiri/ai-agent-skills lateral-thinking
gh skill install Otmanesabiri/ai-agent-skills six-thinking-hats

# Target a specific host and scope when needed
gh skill install Otmanesabiri/ai-agent-skills tradeoff-analysis --agent codex --scope user
```

</details>

---

## Available Skills

### Start here

| Skill | Use it when | References | Registry |
|-------|-------------|------------|----------|
| [`thinking-method-selector`](skills/thinking-method-selector/SKILL.md) | You have a problem or decision but no method in mind. Picks one and runs it. | [Example](skills/thinking-method-selector/references/example.md) · [Playbooks](skills/thinking-method-selector/references/playbooks.md) | [![Clawhub](https://img.shields.io/badge/Clawhub-informational)](https://clawhub.ai/otmanesabiri/thinking-method-selector) |

### Understand a problem

| Skill | Use it when | References | Registry |
|-------|-------------|------------|----------|
| [`five-whys`](skills/five-whys/SKILL.md) | Something failed or keeps recurring and you need the real root cause. | [Example](skills/five-whys/references/example.md) | [![Clawhub](https://img.shields.io/badge/Clawhub-informational)](https://clawhub.ai/otmanesabiri/five-whys) |
| [`analytical-thinking`](skills/analytical-thinking/SKILL.md) | A metric moved or a question needs a driver tree, hypotheses, and evidence. | [Example](skills/analytical-thinking/references/example.md) | [![Clawhub](https://img.shields.io/badge/Clawhub-informational)](https://clawhub.ai/otmanesabiri/analytical-thinking) |
| [`systems-thinking`](skills/systems-thinking/SKILL.md) | A change may ripple across teams or services, or fixes keep backfiring. | [Example](skills/systems-thinking/references/example.md) · [Archetypes](skills/systems-thinking/references/archetypes.md) | [![Clawhub](https://img.shields.io/badge/Clawhub-informational)](https://clawhub.ai/otmanesabiri/systems-thinking) |
| [`first-principles-thinking`](skills/first-principles-thinking/SKILL.md) | You want to question an inherited default or copied approach from scratch. | [Example](skills/first-principles-thinking/references/example.md) | [![Clawhub](https://img.shields.io/badge/Clawhub-informational)](https://clawhub.ai/otmanesabiri/first-principles-reasoning) |
| [`design-thinking`](skills/design-thinking/SKILL.md) | You need to understand real user needs before designing or building. | [Example](skills/design-thinking/references/example.md) | [![Clawhub](https://img.shields.io/badge/Clawhub-informational)](https://clawhub.ai/otmanesabiri/design-thinking) |

### Assess and decide

| Skill | Use it when | References | Registry |
|-------|-------------|------------|----------|
| [`swot-analysis`](skills/swot-analysis/SKILL.md) | You want to assess where a team, product, or company stands and act via TOWS. | [Example](skills/swot-analysis/references/example.md) | [![Clawhub](https://img.shields.io/badge/Clawhub-informational)](https://clawhub.ai/otmanesabiri/swot-analysis) |
| [`tradeoff-analysis`](skills/tradeoff-analysis/SKILL.md) | You must pick between concrete options (A or B, build vs buy). | [Example](skills/tradeoff-analysis/references/example.md) · [ADR template](skills/tradeoff-analysis/references/adr-template.md) | [![Clawhub](https://img.shields.io/badge/Clawhub-informational)](https://clawhub.ai/otmanesabiri/tradeoff-analysis) |
| [`prioritization`](skills/prioritization/SKILL.md) | Work exceeds capacity and you need a ranking (RICE, ICE, MoSCoW, Eisenhower) and cut line. | [Example](skills/prioritization/references/example.md) · [Frameworks](skills/prioritization/references/frameworks.md) | [![Clawhub](https://img.shields.io/badge/Clawhub-informational)](https://clawhub.ai/otmanesabiri/prioritization) |
| [`strategic-thinking`](skills/strategic-thinking/SKILL.md) | You must choose a direction under constraints with explicit bets and non-goals. | [Example](skills/strategic-thinking/references/example.md) | [![Clawhub](https://img.shields.io/badge/Clawhub-informational)](https://clawhub.ai/otmanesabiri/strategic-thinking) |
| [`fermi-estimation`](skills/fermi-estimation/SKILL.md) | You need a defensible rough number fast (capacity, cost, market size). | [Example](skills/fermi-estimation/references/example.md) | [![Clawhub](https://img.shields.io/badge/Clawhub-informational)](https://clawhub.ai/otmanesabiri/fermi-estimation) |
| [`probabilistic-thinking`](skills/probabilistic-thinking/SKILL.md) *(new)* | You need base rates, Bayesian updates, expected value, and asymmetric risk checks. | [Example](skills/probabilistic-thinking/references/example.md) | [![Clawhub](https://img.shields.io/badge/Clawhub-informational)](https://clawhub.ai/otmanesabiri/probabilistic-thinking) |

### Check and de-risk

| Skill | Use it when | References | Registry |
|-------|-------------|------------|----------|
| [`critical-thinking`](skills/critical-thinking/SKILL.md) | You want a claim, plan, or decision stress-tested for logic gaps and bias. | [Example](skills/critical-thinking/references/example.md) · [Biases](skills/critical-thinking/references/biases-and-fallacies.md) | [![Clawhub](https://img.shields.io/badge/Clawhub-informational)](https://clawhub.ai/otmanesabiri/critical-thinking) |
| [`pre-mortem`](skills/pre-mortem/SKILL.md) | Before a launch or commitment: assume it failed and uncover preventable causes. | [Example](skills/pre-mortem/references/example.md) | [![Clawhub](https://img.shields.io/badge/Clawhub-informational)](https://clawhub.ai/otmanesabiri/pre-mortem) |
| [`second-order-thinking`](skills/second-order-thinking/SKILL.md) *(new)* | You want to trace 1st, 2nd, and 3rd-order consequences and incentive shifts over time. | [Example](skills/second-order-thinking/references/example.md) | [![Clawhub](https://img.shields.io/badge/Clawhub-informational)](https://clawhub.ai/otmanesabiri/second-order-thinking) |
| [`ethical-thinking`](skills/ethical-thinking/SKILL.md) | A plan could harm, exclude, or unfairly burden people. | [Example](skills/ethical-thinking/references/example.md) | [![Clawhub](https://img.shields.io/badge/Clawhub-informational)](https://clawhub.ai/otmanesabiri/ethical-thinking) |

### Generate ideas

| Skill | Use it when | References | Registry |
|-------|-------------|------------|----------|
| [`creative-thinking`](skills/creative-thinking/SKILL.md) | You want many fresh options before converging on a choice. | [Example](skills/creative-thinking/references/example.md) | [![Clawhub](https://img.shields.io/badge/Clawhub-informational)](https://clawhub.ai/otmanesabiri/creative-thinking) |
| [`lateral-thinking`](skills/lateral-thinking/SKILL.md) | Ideas feel stuck or incremental and you need a provocation or reframe. | [Example](skills/lateral-thinking/references/example.md) | [![Clawhub](https://img.shields.io/badge/Clawhub-informational)](https://clawhub.ai/otmanesabiri/lateral-thinking) |

### See it from several angles

| Skill | Use it when | References | Registry |
|-------|-------------|------------|----------|
| [`six-thinking-hats`](skills/six-thinking-hats/SKILL.md) | You want facts, feelings, risks, benefits, and new ideas examined separately. | [Example](skills/six-thinking-hats/references/example.md) | [![Clawhub](https://img.shields.io/badge/Clawhub-informational)](https://clawhub.ai/otmanesabiri/six-hats-thinking) |

---

## Multi-Method Playbooks

For high-stakes decisions, run **one skill at a time** in sequence (full guide in [`references/playbooks.md`](skills/thinking-method-selector/references/playbooks.md)):

| Scenario | Recommended sequence |
|----------|----------------------|
| **Major architecture choice** | `first-principles-thinking` → `tradeoff-analysis` *(export ADR)* → `pre-mortem` |
| **Recurring production outage** | `five-whys` → `systems-thinking` |
| **New feature or MVP bet** | `design-thinking` → `prioritization` → `pre-mortem` |
| **Pricing, policy, or incentive shift** | `second-order-thinking` → `ethical-thinking` → `probabilistic-thinking` |
| **Team deadlock or strategy reset** | `six-thinking-hats` → `strategic-thinking` |

---

## Usage Examples

Simply describe your situation and let the agent pick the matching skill, or invoke one explicitly (`/pre-mortem`, `/second-order-thinking`, etc.):

```text
We have to pick a job queue: Postgres, Redis, or a managed service. Team of four.

What could go wrong with the database cutover next Friday?

If we tie engineering bonuses to PR count, what happens 6 months from now?

A prospect wants custom SSO ($10k effort) before signing a $60k deal. What is the expected value?

I have a pile of problems and no idea how to approach them.
```

---

## Quality, Safety & Evals

This repository ships with zero-dependency validation, automated tests, and an LLM trigger-eval harness:

```bash
# 1. Cross-platform validation (Agent Skills spec + manifest/README/skills.sh sync)
python3 scripts/validate_repo.py

# 2. Unit tests (OpenCode V1/V2 plugin + repository validator)
node --test tests/*.test.js
python3 -m unittest discover -s tests -p "test_*.py" -v

# 3. Inspect or run the 304 trigger eval queries (OpenAI / OpenRouter / Ollama)
python3 scripts/run_evals.py --dry-run
OPENAI_API_KEY=sk-... python3 scripts/run_evals.py --model gpt-4o-mini

# 4. Scaffold a new skill and wire all manifests in one command
python3 scripts/new_skill.py my-new-method --group "Assess and decide"
```

Install compatibility is continuously checked across CLIs via [`scripts/test_installs.sh`](scripts/test_installs.sh) — see [docs/README.md](docs/README.md#how-this-is-tested).

---

## Maintainer & Attribution

| | Name | GitHub | Role |
|---|------|--------|------|
| <img src="https://github.com/Otmanesabiri.png?size=120" width="60" height="60" alt="Otmane Sabiri"> | **Otmane Sabiri** | [@Otmanesabiri](https://github.com/Otmanesabiri) | Maintainer & Curator |

Originally created by **Y. Siva Sai Krishna** ([@ysskrishna](https://github.com/ysskrishna)) under the MIT License; extended and maintained in this repository by **Otmane Sabiri** (new skills, deep-dive references, automated evals, unit tests, and cross-platform tooling).

## Changelog & Contributing

- Release history: [CHANGELOG.md](CHANGELOG.md)
- Contributing guide: [CONTRIBUTING.md](CONTRIBUTING.md)
- Agent authoring spec: [AGENTS.md](AGENTS.md)
- Security policy: [.github/SECURITY.md](.github/SECURITY.md)

## License

MIT © Y. Siva Sai Krishna & Otmane Sabiri — see [LICENSE](LICENSE) for full details.

---

<p align="left">
  <a href="https://github.com/Otmanesabiri">Otmane Sabiri on GitHub</a> •
  <a href="https://github.com/Otmanesabiri/ai-agent-skills/issues">Report Issues</a> •
  <a href="https://github.com/Otmanesabiri/ai-agent-skills/blob/main/CONTRIBUTING.md">Contribute</a>
</p>
