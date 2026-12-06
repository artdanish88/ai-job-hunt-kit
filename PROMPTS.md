# Prompts

## Setup check (paste into Claude Code first)
```
Check this job-hunt folder before I run it: confirm cv.md, preferences.md and targets.md exist,
list any required field in preferences.md that is still in [brackets], and read
tools/fetch_jobs.py and tell me in plain words what it will do. Do not change any file.
```

## Run without installing the command
```
Read cv.md, preferences.md and targets.md. Run `python tools/fetch_jobs.py` to collect open roles from the
public career boards. Score each role 0-100 against my CV (role fit 40, skills 35, location/visa 15,
company 10), mark Shortlist (70+, no dealbreakers), Needs review or Skip, with one honest sentence on fit
and the biggest gap. For the top 5, run `python tools/fetch_jobs.py --detail <url>`, re-check the score,
then write results/<run-id>/AI-Job-Hunt.csv, results/<run-id>/summary.md and, for each top role, a cover
note (max 180 words) and an outreach note (max 80 words) in drafts/<run-id>/. Use only facts from my CV.
Never apply, upload my CV, log in or send anything.
```

## Useful follow-ups
```
Make the cover note for J002 more specific to the posting's requirements, still only using my CV facts.
```
```
Which of my skills shows up most often in the shortlisted postings, and which missing skill blocks me most?
```
```
Add these companies to targets.md: <company>, <careers URL>. Work out the board type and slug from the URL.
```
```
Turn the shortlist into a 7-day plan: which role to apply for each day and what to prepare.
```
