# python3 scripts/content-src/make.py  -> writes practice.json for every unit (MC sets and the essays).
import json, os, random, runpy
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
E = runpy.run_path(os.path.join(HERE, "essays.py"))
M = runpy.run_path(os.path.join(HERE, "mcq.py"))
MM = runpy.run_path(os.path.join(HERE, "mcq_mid.py"))

def paras(name):
    return [p.strip() for p in open(os.path.join(HERE, "passages", name + ".txt")).read().split("\n\n") if p.strip()]

SOURCES = {
 "banneker": {"title": "Benjamin Banneker, letter to Thomas Jefferson (1791), excerpt", "attr": "Public domain. Text as printed in William Wells Brown, The Black Man (1863); a few sentences of the letter are left out between paragraphs.", "label": "Primary source", "paras": paras("banneker")},
 "sentiments": {"title": "Declaration of Sentiments, Seneca Falls Convention (1848), excerpt", "attr": "Public domain. Some of the grievances are left out.", "label": "Primary source", "paras": paras("sentiments")},
 "bush": {"title": "President George W. Bush, address to the nation, September 11, 2001", "attr": "Public domain (a U.S. government work). Full text.", "label": "Primary source", "paras": paras("bush")},
 "douglass": {"title": "Frederick Douglass, \"What to the Slave Is the Fourth of July?\" (speech in Rochester, New York, July 5, 1852), excerpt", "attr": "Public domain. Text as printed in Douglass, My Bondage and My Freedom (1855); some paragraphs are left out.", "label": "Primary source", "paras": paras("douglass")},
 "lincoln": {"title": "Abraham Lincoln, Second Inaugural Address (March 4, 1865)", "attr": "Public domain (a U.S. government work). Full text.", "label": "Primary source", "paras": paras("lincoln")},
 "phones": {"title": MM["PHONES_TITLE"], "attr": "A practice draft written for this kit.", "label": "Practice draft", "paras": MM["PHONES_PARAS"]},
 "trail": {"title": MM["TRAIL_TITLE"], "attr": "A practice draft written for this kit.", "label": "Practice draft", "paras": MM["TRAIL_PARAS"]},
 "draft": {"title": M["DRAFT_TITLE"], "attr": "A practice draft written for this kit.", "label": "Practice draft", "paras": M["DRAFT_PARAS"]},
}

def build(prefix, items, seed, src):
    n = len(items); order = ([0, 1, 2, 3] * n)[:n]; random.Random(seed).shuffle(order); qs = []
    for i, (skill, stem, right, wrongs, exp) in enumerate(items):
        assert len(wrongs) == 3, stem
        assert len(right) < max(len(w[0]) for w in wrongs), "%s%d: right longest" % (prefix, i + 1)
        t = order[i]; opts = [w[0] for w in wrongs]; why = [w[1] for w in wrongs]
        opts.insert(t, right); why.insert(t, "")
        qs.append({"id": "%s%d" % (prefix, i + 1), "type": "mcq", "skill": skill, "topic": skill, "stem": stem,
                   "options": opts, "ans": t, "exp": exp, "why": why, **({"src": src} if src else {})})
    return qs

MC_TIPS = ["Read the questions first, then the passage, so you know what to look for.",
 "These are practice questions written for this kit in the style of the AP exam's reading questions. Every set here is also in the mock midterm.",
 "\"Primarily\" and \"chiefly\" mean pick the BEST answer: several can be partly true.",
 "Watch for choices that are too extreme or that describe something the passage doesn't do."]

def essay(e):
    ra = e["kind"] == "ra"
    PH, SK, PR, EA = (E["RA_PH"], E["RA_SKILL"], E["RA_PROMPT"], E["RA_EARNS"]) if ra else (E["ARG_PH"], E["ARG_SKILL"], E["ARG_PROMPT"], E["ARG_EARNS"])
    parts = []
    for k in "ABCDE":
        model, check, labels = e["parts"][k]
        assert len(check) == len(labels), e["id"] + k
        parts.append({"k": k, "prompt": PR[k], "skill": SK[k], "ph": PH[k], "model": model, "earns": EA[k], "check": check, "checkLabels": labels})
    q = {"id": e["id"], "type": "saq", "laq": True, "kind": e["kind"], "label": "Rhetorical analysis essay" if ra else "Argument essay",
         "title": e["title"], "lead": e["lead"], "parts": parts, "gem": E["RA_GEM"] if ra else E["ARG_GEM"]}
    if e["src"]: q["src"] = e["src"]
    return q

ESSAY_TIPS = {
 "ra": ["On the midterm you choose ONE essay: a rhetorical analysis or an argument. Here each part of the essay has its own box so you can check it against a model.",
        "Before writing: TAG, the command, the conquer question (\"What...?\"), then inform + persuade. Find 2 pieces of evidence each in the beginning, middle and end.",
        "Name specific choices and a specific purpose; never \"ethos, pathos, logos\" or \"to convey his message.\" Use active verbs, not \"uses.\"",
        "Scoring here is by part (5 boxes); the real rubric is 6 points: thesis 1, evidence and commentary 4 (all body paragraphs together), sophistication 1."],
 "arg": ["On the midterm you choose ONE essay: a rhetorical analysis or an argument. Here each part of the essay has its own box so you can check it against a model.",
         "Before writing: gut reaction, then a REHUGO brainstorm for both sides. Argue the side with the most SPECIFIC evidence (named books, events, laws, experiences).",
         "Take a position that says why, not just yes or no. A counterargument paragraph that concedes and then rebuts is one road to sophistication.",
         "Scoring here is by part (5 boxes); the real rubric is 6 points: thesis 1, evidence and commentary 4 (all body paragraphs together), sophistication 1."],
}

def write(unit_dir, sections):
    p = os.path.join(ROOT, "content", unit_dir, "practice.json")
    json.dump({"sections": sections}, open(p, "w"), indent=1, ensure_ascii=False)
    print("wrote", p, sum(len(s["questions"]) for s in sections), "questions")

def mc(name, key, items, seed, prefix, tips=MC_TIPS):
    return {"name": name, "mode": "practice", "tips": tips, "sources": {key: SOURCES[key]}, "questions": build(prefix, items, seed, key)}
DRAFT_TIPS = ["These questions ask how to improve a student's draft, like the AP exam's writing questions.", "Ask what the writer is trying to do in that spot (preview, explain, transition, concede, end), then pick the revision that does it best."]
write("unit-01-situation", [mc("Set A: Reading a speech (9/11 address)", "bush", M["BUSH"], 11, "A"), mc("Set D: Reading a speech (Douglass, 1852)", "douglass", MM["DOUGLASS"], 44, "D")])
write("unit-02-choices", [mc("Set B: Reading a declaration (1848)", "sentiments", M["SENTIMENTS"], 22, "B"), mc("Set E: Reading a speech (Lincoln, 1865)", "lincoln", MM["LINCOLN"], 66, "E")])
write("unit-03-argument", [mc("Set C: Revising a draft", "draft", M["DRAFT"], 33, "C", DRAFT_TIPS), mc("Set F: Revising a draft (phones)", "phones", MM["PHONES"], 77, "F", DRAFT_TIPS), mc("Set G: Revising a draft (rail trail)", "trail", MM["TRAIL"], 88, "G", DRAFT_TIPS)])
write("unit-05-vocab", [{"name": "Vocabulary check", "mode": "practice", "tips": ["Replace the words in capitals with the word from your list that means the same thing.", "Read the whole sentence: the right word fits both the meaning and the grammar."], "questions": build("V", M["VOCAB"], 55, None)}])
ras = [essay(e) for e in E["ESSAYS"] if e["kind"] == "ra"]
args = [essay(e) for e in E["ESSAYS"] if e["kind"] == "arg"]
write("unit-04-essays", [
 {"name": "Rhetorical analysis essays", "mode": "practice", "tips": ESSAY_TIPS["ra"], "sources": {k: SOURCES[k] for k in ("banneker", "sentiments", "bush")}, "questions": ras},
 {"name": "Argument essays", "mode": "practice", "tips": ESSAY_TIPS["arg"], "sources": {}, "questions": args},
])
