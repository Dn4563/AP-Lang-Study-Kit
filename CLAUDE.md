# How David wants new units built (AP English Language)

These apply to every new unit in this kit, and to any rework of an old one. This is a writing course: applied questions put the idea to work on a short passage, a thesis or a draft sentence (which choice is this, what does it do, which revision is best), not recite definitions.

## Learn questions
- Turn on mixed Learn questions for the unit: set `"learnMix": true` on the unit in `content/course.json`.
- Write `asks.json` for the unit with one applied question for every card (`scripts/asks-src/uN.py`, then `python3 scripts/asks-src/mkasks.py scripts/asks-src/uN.py content/<dir> --write`). Every wrong choice gets a `why`, and the right answer is never the longest choice. The script checks this.
- Both kinds of questions stay: Learn picks a definition question or an applied question at random. A missed term comes back 2 or 3 questions later, asked the other way.
- Turn on old unit recall for every unit after the first: set `"recall": true` on the unit in `content/course.json`.

## Cards
- One fact per card. Definitions explain the idea in other words, not repeat the term.

## Units
- Current state of every site and unit: see `STATUS.md` in the Study-Hub-by-David repo.

## Sources and privacy
- Class materials are in David's Google Drive: School 2026-27 → AP Lang (Teacher Materials, My Essays & Work, Midterm 2026).
- Keep the teacher's name, classmates' names and class codes off the site.
- Don't copy copyrighted passages or question sets onto the site (Fiveable's questions, the 2025 exam's Rez Life passage, newspaper editorials and news quotes). Write our own questions; practice passages are public domain (Banneker 1791, the Declaration of Sentiments 1848, Douglass 1852, Lincoln's Second Inaugural 1865, the 9/11 presidential address 2001) or written for the kit.
- Essays: content in `scripts/content-src/essays.py`; `python3 scripts/content-src/make.py` writes `practice.json`. Every essay part needs a key-word checklist its model passes (npm test checks this).

## Process
- When David sends material for a test, add its date to that unit in the hub's `courses.json` as `"testDate": "YYYY-MM-DD"`. Don't add status labels.
- Don't invent content. Mark anything not in David's sources VERIFY.
- Run `npm test`, show screenshots and examples, and wait for David's OK before pushing to `main`.
- Keep `STATUS.md` in the Study-Hub-by-David repo up to date after every change, and tell David in a few short lines what changed.
- Every change pushed to `main` gets an entry in the hub's `news.json`. When a new kit is added, its entry gets `"everyone": true`.
- Before building anything, describe the plan to David in the chat in plain words and wait for his OK.

## Midterm
- The midterm (Mon Dec 14) is 2 hours: a multiple-choice section (about 60 questions, David's estimate, VERIFY) and one essay, where each student chooses a rhetorical analysis OR an argument essay (from David, Dec 7-8).
- The mock is every MC set in Parts 1-3 (`"mc": 60`, `"mcPer": {"u1": 17, "u2": 16, "u3": 27}`, passage sets stay whole), then one prompt of each essay kind (`"laq": 2, "laqKinds": ["ra", "arg"]`). Adding a set changes the counts: update `mcPer` to match.
- MC sets are in `scripts/content-src/mcq.py` and `mcq_mid.py`: reading sets on public-domain passages and writing sets that revise drafts written for the kit. Fiveable's printable is a style reference only.
