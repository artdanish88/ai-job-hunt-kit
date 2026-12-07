# AI Job Hunt Kit (Claude Code)

**by AIVZA**: free resources for the YouTube video ["I Built an AI Job Search Agent with Claude Code"](https://www.youtube.com/watch?v=EWI2dZCQBnQ).

Turn your CV and job preferences into a researched shortlist you can review. You type `/jobhunt` in Claude Code, and the kit:

1. reads your CV, preferences and target companies;
2. collects open roles from **public company career boards** (Greenhouse, Ashby, Lever). There is no login, no LinkedIn account and no scraping behind a password;
3. scores every role against your CV and explains the fit and the biggest gap;
4. reads the real job descriptions of the top matches and drafts a tailored **cover note** and a short **outreach message** for each.

**You stay in control.** The kit researches and drafts. It never applies for jobs, uploads your CV, logs in anywhere or sends messages.

## What's included
| File | Purpose |
|---|---|
| `.claude/commands/jobhunt.md` | The complete workflow, installed as `/jobhunt` |
| `jobhunt-SKILL.md` | The same workflow packaged as a Claude Code skill |
| `tools/fetch_jobs.py` | Reads public job boards (standard-library Python, no packages to install) |
| `.claude/settings.json` | Safe permissions: read the folder, write only to `results/` and `drafts/`, run only the fetch script |
| `cv.md` | A **sample** CV (made-up person). Replace it with yours |
| `preferences.md` | Title keywords, locations, dealbreakers and run limits |
| `targets.md` | Companies to search (AI-industry example list) |
| `PROMPTS.md` | A copy-and-paste prompt for use without the command, plus follow-ups |
| `examples/sample-run/` | Real output from one run with the sample CV |

## 1. Requirements
- [Claude Code](https://docs.claude.com/en/docs/claude-code/overview) (any plan that includes Claude Code)
- Python 3.9 or newer (`python --version`)

## 2. Make the kit yours
1. Download this repo (Code, then Download ZIP) and unzip it into a folder such as `job-agent`.
2. Replace `cv.md` with your own **factual** experience. Never put passwords or ID numbers in it.
3. Edit `preferences.md`:
   - **Title keywords:** the words that must appear in a job title;
   - **Avoid keywords;**
   - **Locations** (`remote` counts);
   - your dealbreakers and run limits.
4. Edit `targets.md`. One line per company: `- Company | greenhouse/ashby/lever | slug`. To find a slug, open the company's job page:
   - `job-boards.greenhouse.io/<slug>/...`
   - `jobs.ashbyhq.com/<slug>/...`
   - `jobs.lever.co/<slug>/...`

## 3. Run it
```bash
cd job-agent
claude
```
Then type:
```
/jobhunt
```
No command? Use the skill (copy `jobhunt-SKILL.md` to `.claude/skills/jobhunt/SKILL.md`) or paste the prompt from `PROMPTS.md`.

## What you get
```
results/<run-id>/candidates.json      every matching open role
results/<run-id>/AI-Job-Hunt.csv      ranked list: status, score, why it fits, biggest gap, link
results/<run-id>/summary.md           what was searched + shortlist table
drafts/<run-id>/J001-...-cover.md     tailored cover note (max 180 words)
drafts/<run-id>/J001-...-outreach.md  short outreach note (max 80 words)
```

## Good to know
- Scores are AI judgement, not facts. Always read the real posting before you apply.
- Drafts only use facts from your CV. Check every line anyway.
- Public boards change, and some companies use other systems (Workday and others) that this kit skips.
- Be kind to the job boards: the script makes one request per company per run.

## Watch the video
- Video: [I Built an AI Job Search Agent with Claude Code (Free GitHub Kit)](https://www.youtube.com/watch?v=EWI2dZCQBnQ)
- Channel: [AIVZA on YouTube](https://www.youtube.com/@aivza)

MIT License. Use it, change it, share it.
