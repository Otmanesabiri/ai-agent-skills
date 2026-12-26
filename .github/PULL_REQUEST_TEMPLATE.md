## Summary
- What changed and why?

## Checklist
- [ ] `python3 scripts/validate_repo.py` passes with 0 errors and 0 warnings
- [ ] `node --test tests/*.test.js` and `python3 -m unittest discover -s tests -p "test_*.py"` pass
- [ ] If adding/updating a skill: `SKILL.md` description is 200–250 chars and synced with `.claude-plugin/marketplace.json`
- [ ] If adding a skill: `README.md`, `skills.sh.json`, `thinking-method-selector`, `evals/`, and `references/example.md` updated
- [ ] No pipe-to-shell download patterns introduced (Hermes security rule)
