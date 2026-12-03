# Contributing

Thanks for helping. Read `AGENTS.md` first: it has the layout, commands and the rules every change follows. This file covers the common contributions.

## Ground rules

- **Synthetic data only.** Never attach, commit or paste a real chat export, not even a "harmless" one. Build test data with `tests/fixtures.py`. Invent every title and message.
- **No new runtime dependencies.** The CLI is Python 3.8+ standard library and runs offline. Dev-only tools (e.g. Playwright for screenshots) stay out of `skills/`.
- **Run the tests:** `py -3 -m unittest` on Windows, `python3 -m unittest` elsewhere.
- **Commits:** [Conventional Commits](https://www.conventionalcommits.org) (`feat:`, `fix:`, `docs:`, `test:`, `chore:`), one logical change per commit.

## Add a new chat source

1. Write `skills/ai-wrapped/scripts/ai_wrapped/parsers/<source>.py` with two functions:
   - `detect(name, doc)`: return `True` if this decoded JSON document belongs to your source. Check the content (keys and shapes), not the file name.
   - `parse(doc)`: return a list of conversations in the internal format documented at the top of `parsers/__init__.py`. Timestamps are aware UTC datetimes, and roles are `user` or `assistant`.
2. Add the module to `PARSERS` in `parsers/__init__.py`.
3. Add a synthetic builder to `tests/fixtures.py` and tests to `tests/test_parsers.py`. Cover at least detection, message order, roles, timestamps, and a document that must *not* be detected.
4. Add the source name to `skills/ai-wrapped/references/schema.md` (`sources[]`), to the export instructions in both READMEs, and to step 1 of `SKILL.md`.

Be defensive: export formats are undocumented and change. Skip what you don't understand rather than crash, and never print message text in errors.

## Change the template or translations

- Every visible string lives in `skills/ai-wrapped/assets/i18n/en.json` and `id.json`, with identical keys.
- Keep the design rules in `AGENTS.md` and the system in `DESIGN.md`: original identity, mobile-first, `prefers-reduced-motion`, "estimate" labels.
- Run `./dev.sh` (needs Python 3 and Node; it installs Playwright on first run). It rebuilds `examples/` and `docs/demo.jpg`, screenshots every slide at 390×844 into `work/shots/<page>/` (with a `sheet.png` contact sheet), saves the poster and checks it is a 1080×1920 PNG, and fails on text that is clipped, off-screen or overlapping. Look at the screenshots yourself too: the checks catch collisions, not ugliness.

## Change SKILL.md

Keep it agent-agnostic (spec frontmatter fields only, no tool names specific to one agent). Rerun the cases in `tests/skill-evals/` with your agent: give it the skill folder, the case's `files/` and the prompt in `prompt.md`, then check the result against the statements in `graders/`. The case folders follow the `claude plugin eval` layout; they live outside the skill folder so they don't get installed with it.

## Report a parsing problem

Open an issue with the source, the export date, the error line from the CLI, and the **structure** of the failing file: key names and value types. Don't include the content. Something like this prints the shape without any text:

```
py -3 -c "import json,sys; d=json.load(open(sys.argv[1],encoding='utf-8')); f=lambda v,n=0: {k: f(x,n+1) for k,x in list(v.items())[:30]} if isinstance(v,dict) and n<4 else ([f(v[0],n+1)] if isinstance(v,list) and v and n<4 else type(v).__name__); print(json.dumps(f(d),indent=1))" conversations.json
```
