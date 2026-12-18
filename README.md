# Learning Coach

**Evidence-based study plans, quizzing and tutoring for any subject — retrieval, spacing, interleaving, worked examples — without doing graded work.**

A [Claude Agent Skill](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview)
(Learning). Built from current primary sources — standards bodies, official documentation,
peer-reviewed research and recognised practitioners — and checked in December 2026.
Time-sensitive facts are dated inside the files; re-verify anything you rely on.

## What's inside

```
learning-coach/
├── SKILL.md        # when to use it, method, rules (loaded first)
├── scripts/        # small standard-library Python calculators (run with --help)
└── references/     # detailed reference files, loaded only when needed
```

| File | Contents |
|---|---|
| `references/academic-integrity.md` | Academic integrity |
| `references/error-log-template.md` | Error log |
| `references/language-learning.md` | Learning a language |
| `references/learning-to-code.md` | Learning to code |
| `references/quiz-formats.md` | Quiz and practice formats |
| `references/sources.md` | Sources |
| `references/study-plan-builder.md` | Building a study plan |
| `references/techniques-evidence.md` | Learning techniques and the evidence |
| `references/tutor-behaviours.md` | How a good tutor behaves |

| Script | What it does |
|---|---|
| `scripts/spacing_schedule.py` | Spaced-review study schedule from a start date to an exam date. |

Every script uses only the Python standard library, makes no network calls and has a `--selftest` flag.

## Install

**Claude Code (all projects)**
```bash
git clone https://github.com/SaifMHAlrefay/learning-coach ~/.claude/skills/learning-coach
```

**Claude Code (one project)**
```bash
git clone https://github.com/SaifMHAlrefay/learning-coach .claude/skills/learning-coach
```

**Claude.ai / Claude desktop app**: download [`dist/learning-coach.skill`](dist/learning-coach.skill) (a ready-made
skill package) and upload it under Settings → Capabilities → Skills (the exact menu may change).

## Example prompts

> My exam is in three weeks; build me a study plan.

> Quiz me on thermodynamics, one question at a time.

> I keep forgetting Arabic vocabulary — what should I change?

> Here's my Python solution; give me hints, not the answer.

> Make flashcards from these lecture notes.

## Sources

Every claim traces to `references/sources.md`. Corrections and updates are welcome via issues
or pull requests.

## License

MIT © 2026 SaifMHAlrefay
