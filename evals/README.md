# Trigger eval queries

One file per skill: `evals/<skill-name>.json`. Each file is an array of `{ "query": "...", "should_trigger": true|false }`.

- `should_trigger: true`: realistic prompts where the skill should load. Most do not name the method.
- `should_trigger: false`: near-misses that share keywords or topics but need a different approach (often a sibling skill or plain execution).

Rules for adding queries:

- Write them like real chat messages: casual, some typos, some context.
- Keep 8 positives and 8 negatives per skill. Make at least half of the negatives close to a sibling skill's territory.
- Keep these files outside `skills/` so they are not shipped with installs.

## Running the eval suite

`python3 scripts/validate_repo.py` checks that each file exists and has the right shape.

To run automated trigger evaluation against any OpenAI-compatible LLM endpoint (OpenAI, OpenRouter, Ollama, vLLM):

```bash
# Offline dataset inspection
python3 scripts/run_evals.py --dry-run

# Full evaluation across all 19 skills (304 queries)
OPENAI_API_KEY=sk-... python3 scripts/run_evals.py --model gpt-4o-mini

# Single skill or local Ollama model
OPENAI_BASE_URL=http://localhost:11434/v1 OPENAI_API_KEY=ollama \
  python3 scripts/run_evals.py --model llama3.1 --skill second-order-thinking
```

The methodology follows <https://agentskills.io/skill-creation/optimizing-descriptions>.
