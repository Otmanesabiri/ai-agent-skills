# Contributing to Thinking Methods (`ai-agent-skills`)

Contributions are welcome — whether you are proposing a new thinking method, sharpening trigger evals, improving reference sheets, or fixing an install issue on a specific coding CLI.

## Quick setup

No third-party dependencies are required to validate or test this repository:

```bash
# Cross-platform validation (works on macOS, Linux, Windows)
python3 scripts/validate_repo.py

# Full bash audit (Linux / macOS / Git Bash)
bash validate-skills.sh

# Unit tests (Node.js >= 18 and Python 3.10+)
node --test tests/*.test.js
python3 -m unittest discover -s tests -p "test_*.py" -v
```

## Adding a new thinking skill

1. Scaffold the skill and manifest entries automatically:

   ```bash
   python3 scripts/new_skill.py <skill-name> --group "Assess and decide"
   ```

2. Edit `skills/<skill-name>/SKILL.md`:
   - Keep `SKILL.md` **≤ 120 lines**; move deep reference material into `references/`.
   - Keep frontmatter `description` between **200 and 250 characters** (so Kimi Code never clips the `Skip` clause), starting with `Use ` and ending with a `Skip ...` clause.
   - Include the gather-first rule, light path, and untrusted-content rule (required by validation).
3. Complete `skills/<skill-name>/references/example.md` with one realistic worked example.
4. Replace placeholders in `evals/<skill-name>.json` with **8 positive** and **8 near-miss negative** queries.
5. Update `README.md`, `.claude-plugin/marketplace.json` (exact description match), and `skills/thinking-method-selector/SKILL.md` (table + fallback outline).
6. Run `python3 scripts/validate_repo.py` and optionally test trigger accuracy with `python3 scripts/run_evals.py --skill <skill-name>`.

See [AGENTS.md](AGENTS.md) for the complete authoring specification.
