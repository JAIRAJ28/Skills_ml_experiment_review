# How this skill was built (step by step)

A skill is a folder with one `SKILL.md` file. The AI reads its name and description to decide when to use it, then follows the instructions inside. Here is how `ml-experiment-review` went from idea to published repo.

## 1. Pick a repeat job
Reviewing ML experiments for leakage, bad splits and weak metrics. I repeat it often, and the checklist and the order of checks are knowledge a plain "review this" prompt doesn't have.

## 2. Create the skill file
Path: `.claude/skills/ml-experiment-review/SKILL.md` (Claude Code loads skills from this exact path).

```
---
name: ml-experiment-review          <- must match the folder name
description: Reviews an ML ...      <- what it does AND when to use it
---
(instructions in plain English)
```

The instructions hold the checks in order, the exact output format, and rules such as "only report what you can quote from the code".

Restart Claude Code once so it notices the new folder.

## 3. Check the description triggers
In a fresh chat, ask in plain words without naming the skill: *"Check my training script, the accuracy looks too good."* Claude loaded the skill on its own.

## 4. Test on new inputs
Fresh chat each time, call it with `/ml-experiment-review <file>`. Three test files:

| File | Purpose | Result |
|---|---|---|
| `churn_flawed.py` | leakage, test-set tuning, 4% churn | all planted flaws found |
| `sentiment_timeseries_flawed.py` | time-ordered data, shared reviewers | all planted flaws found |
| `house_prices_clean.py` | a correct script | no problems invented |

## 5. Fix the skill, not the answer
One run reported a guess (possible repeated IDs) as a Warning. Saying "move that" would fix one output. Instead I changed the skill, so every future run behaves right:
- Anything only *possible* goes under "Could not verify".
- "Where" quotes the code instead of relying on line numbers.
- Missing seeds and unpinned versions are one finding.

## 6. Add a reference file
`references/example-review.md` holds a finished review. `SKILL.md` points to it so the AI has a style to match.

## 7. Write the README
One-line summary, one messy input, the real output the skill produced, install steps.

## 8. Publish
```
git add .
git commit -m "..."
git push origin main
```
Then open the repo in a private browser window to confirm it's public, and test from the repo: paste the published `SKILL.md` into a fresh chat with the README's input.

## Use it
Copy the `ml-experiment-review/` folder into `~/.claude/skills/` (all projects) or `.claude/skills/` (one project), restart Claude Code, and run:

```
/ml-experiment-review path/to/your_script.py
```
