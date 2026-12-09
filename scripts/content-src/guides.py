# python3 scripts/content-src/guides.py -> guide.json (chains, tables, cheat sheet) and watch.md for every unit.
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cheat import CHEAT
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))

def T(title, rows, deck=None):
    t = {"title": title, "rows": rows}
    if deck: t["deck"] = deck
    return t

G = {
"unit-01-situation": {
 "flows": [
  {"id": "F1", "title": "Before you analyze: the six questions", "deck": 1, "steps": ["Who is speaking? (speaker, persona)", "Who is listening? (audience and what they value)", "What's going on? (context: time, place, occasion)", "Why now? (exigence)", "What does the speaker want? (purpose: to + verb)", "How will they get it? (choices, appeals, tone)"]},
  {"id": "F2", "title": "Bush's 9/11 address: how the tone moves", "deck": 1, "steps": ["Grief: \"disbelief, terrible sadness\"", "Resolve: \"our country is strong\"", "Action: the government's steps", "Comfort: Psalm 23", "Hope: \"we go forward to defend freedom\""]},
 ],
 "tables": [
  T("SPACEM CAT", [["Letter", "Ask", "Example (9/11 address)"], ["Speaker", "Who, and why trust them?", "The president"], ["Purpose", "To + verb: what do they want?", "To comfort the nation and restore confidence"], ["Audience", "Who, and what do they value?", "Americans, Congress, allies, the attackers"], ["Context", "Time, place, occasion", "Evening of Sept. 11, 2001, on television"], ["Exigence", "Why now?", "Thousands killed that morning"], ["Message", "Main idea", "We are still one strong nation"], ["Choices", "Structure, diction, syntax, devices", "Imagery, steel metaphor, list of actions"], ["Appeals", "Which, where, effect", "Pathos (grief), logos (steps), ethos (office)"], ["Tone", "Attitude and shifts", "Sad, then resolved, then hopeful"]], 1),
  T("Purpose vs. claim", [["", "Claim", "Purpose"], ["What it is", "What the writer argues is true", "What the writer wants to happen"], ["Banneker", "Slavery contradicts the principle that all are equal", "To move Jefferson to act against prejudice and slavery"]], 1),
 ],
 "cheat": [
  {"title": "SPACEM CAT", "kind": "list", "items": ["Speaker: who, and their credibility (or persona).", "Purpose: to + verb; inform (understand) and persuade (do).", "Audience: who, and the values the writer assumes.", "Context: time, place, occasion.", "Exigence: the spark. Why now?", "Message: the main idea.", "Choices, Appeals, Tone: how the writer works."]},
  {"title": "Appeals", "kind": "list", "items": ["Ethos: credibility. Pathos: emotion (name which!). Logos: reason, facts, cause and effect.", "Don't list \"ethos, pathos, logos\" in a thesis: name the specific move.", "Concession builds ethos; audience-specific appeals speak to their priorities."]},
 ],
 "topicDeck": {"Rhetorical situation": 1, "Choices": 1, "Line of reasoning": 1, "Appeals": 2, "Audience": 1, "Tone": 1},
 "watch": [
  "(deck 1) Purpose is not the claim. The claim is what the writer argues; the purpose is what the writer wants the audience to understand or do. Write the purpose as \"to + verb.\"",
  "(deck 1) Exigence vs. context: exigence is the specific spark (\"Why now?\"); context is the time, place and occasion around it.",
  "(deck 1) The speaker isn't always the author (persona). In the Little Mermaid slides, Sebastian is a character the songwriters created.",
  "(deck 1) Your slides label Triton, Ursula and Sebastian with credibility, emotion and reason. Read them as examples of appeals, not as fixed rules.",
  "(deck 2) Pathos: always name the emotion (pity, pride, fear, grief). \"Uses pathos\" alone earns nothing.",
 ]},
"unit-02-choices": {
 "flows": [
  {"id": "F1", "title": "Writing about any choice", "deck": 1, "steps": ["Name it precisely (\"clinical diction,\" \"short, assertive sentences\")", "Quote a short example", "Say what it does to THIS audience", "Tie it to the writer's purpose"]},
 ],
 "tables": [
  T("Diction pairs", [["Kind", "Sounds", "Example"], ["Concrete / abstract", "Vivid and physical / big principles", "\"steel\" / \"freedom\""], ["Colloquial / formal", "Casual / official", "\"a bad break\" / \"remuneration\""], ["Monosyllabic / polysyllabic", "Blunt / learned", "\"we will not fail\" / \"incontrovertible\""], ["Denotation / connotation", "Dictionary / feeling", "house / home"]], 1),
  T("Sentence shapes", [["Shape", "What it does"], ["Short, assertive", "Certainty and force"], ["Parallel", "Equal items, rhythm, piling up"], ["Periodic", "Point last: suspense"], ["Loose", "Point first, details after"], ["Subordination", "One idea depends on another"], ["Coordination", "Ideas presented as equal"]], 2),
  T("Modes of development", [["Mode", "Question it answers"], ["Narration", "What happened?"], ["Description", "What is it like?"], ["Process analysis", "How does it work?"], ["Exemplification", "What are examples?"], ["Comparison/contrast", "How alike or different?"], ["Classification", "What goes together, and why?"], ["Definition", "What does it mean?"], ["Cause and effect", "Why, and what results?"]], 4),
 ],
 "cheat": [
  {"title": "How to write about it (teacher's cheat sheet)", "kind": "list", "items": ["Diction: always with a descriptor (\"employs violent diction\").", "Syntax: describe the structure first (\"short, assertive sentences\"), then its effect.", "Rhetorical question: say what it questions.", "Tone shift: \"the tone shifts from X to Y.\"", "Juxtaposition: name the two things and the relationship.", "Repetition: only when it's on purpose, not just the topic.", "Irony: the gap between expectation and reality."]},
  {"title": "Arrangement", "kind": "list", "items": ["Modes: narration, description, process, exemplification, comparison, classification, definition, cause and effect.", "Organization: chronological, order of importance, spatial, past/present/future."]},
 ],
 "topicDeck": {"Choices": 3, "Claims": 3, "Reasoning": 4, "Audience": 1, "Line of reasoning": 4},
 "watch": [
  "(deck 1) \"Uses diction\" says nothing: every word has diction. Name the kind and the effect.",
  "(deck 2) Repetition counts as a choice only when it's deliberate, not when a word repeats because it's the topic.",
  "(deck 3) A device is only worth naming if you explain what it does. A paragraph of labels is summary, not analysis.",
  "(deck 3) Analogy and comparison only work if the audience understands the familiar side. Ask: would THIS audience get it?",
 ]},
"unit-03-argument": {
 "flows": [
  {"id": "F1", "title": "Policy argument: fact → value → policy", "deck": 1, "steps": ["Fact: the problem exists", "Value: why it's a problem", "Policy: the change that fixes it"]},
  {"id": "F2", "title": "The classical model", "deck": 2, "steps": ["Introduction (exordium): interest + ethos", "Narration: background facts", "Confirmation: the proof", "Refutation/concession: answer the other side", "Conclusion: restate the strongest point"]},
  {"id": "F3", "title": "Answering the other side", "deck": 2, "steps": ["Concession: \"Yes, that's true.\"", "Rebuttal: \"Yes, but...\"", "Refutation: \"No, and here's proof.\""]},
 ],
 "tables": [
  T("Three kinds of claims", [["Claim", "Asks", "Example"], ["Fact", "Is it true?", "Social media is the main cause of teen anxiety"], ["Value", "Is it good or bad?", "The film is flawed but worthwhile"], ["Policy", "What should we do?", "High schools should start at 8:30 or later"]], 1),
  T("Thesis types", [["Type", "Looks like", "Use when"], ["Closed", "Claim + because + reasons", "Timed essays"], ["Open", "Claim, no list", "Many reasons"], ["Counterargument", "Although X, Y", "To look fair and reasonable"]], 1),
  T("REHUGO", [["Letter", "Source", "Tip"], ["R", "Reading", "Books you know well; discuss by theme"], ["E", "Entertainment", "Films, TV, music with serious themes"], ["H", "History", "Name the exact event"], ["U", "Universal truths", "Know who said it"], ["G", "Government, current events", "Be a student of the world"], ["O", "Observations", "Your own experience"]], 3),
 ],
 "cheat": [
  {"title": "Claims and theses", "kind": "list", "items": ["A claim is arguable: not a topic, not a fact.", "Fact / value (criteria!) / policy (should).", "Closed thesis lists reasons; open doesn't; counterargument thesis concedes then refutes.", "Qualify: \"most,\" \"often,\" not \"always.\""]},
  {"title": "Reasoning", "kind": "list", "items": ["Induction: examples → rule. Deduction: rule → case.", "Syllogism: major premise, minor premise, conclusion. Attack a premise.", "Hasty generalization: too few cases. Fix with \"some.\"", "Rogerian: common ground and compromise, not victory."]},
  {"title": "Evidence", "kind": "list", "items": ["REHUGO for ideas; label G / SS / S and use S.", "Embed quotes; follow every piece with commentary.", "Order examples so the order builds the reasoning.", "Switch sides if the other side has the specific evidence."]},
 ],
 "topicDeck": {"Thesis": 1, "Commentary": 3, "Syntax": 2, "Transitions": 2, "Counterargument": 2, "Audience": 3, "Punctuation": 2, "Conclusion": 2},
 "watch": [
  "(deck 1) Your slides: purpose is not the claim, and a topic is not a claim. \"Single-sex classrooms\" is a topic; \"single-sex classrooms are ineffective because...\" is a claim.",
  "(deck 2) Concession, rebuttal and refutation are different moves: accept, push back, disprove.",
  "(deck 3) The argument essay's audience is well-read (AP and college teachers). Vague evidence (\"in WWII lots of bad things happened\") costs credibility.",
 ]},
"unit-04-essays": {
 "flows": [
  {"id": "F1", "title": "Rhetorical analysis: from prompt to essay", "deck": 2, "steps": ["TAG: title, author, genre", "Mark the exigence details for an appositive", "Command: from \"analyze\" to the end", "Conquer question: \"What...?\" (no strategies)", "Answer it: inform (understand) + persuade (do)", "Six pieces of evidence: 2 beginning, 2 middle, 2 end", "Thesis: choices + inform + persuade", "Body: topic sentence, evidence, 2+ sentences of commentary, back to purpose", "Glass slipper conclusion"]},
  {"id": "F2", "title": "Argument: from prompt to essay", "deck": 3, "steps": ["What is the prompt asking? Possible positions?", "Gut reaction", "REHUGO brainstorm for both sides", "Label evidence G / SS / S", "Pick the side with the specific evidence", "Thesis that says why", "2 or 3 body paragraphs, ordered so they build", "Counterargument: concede, then rebut", "Conclusion: implications or limits"]},
 ],
 "tables": [
  T("The 6-point rubric", [["Row", "Points", "Earns it", "Doesn't"], ["A: Thesis", "1", "Defensible; RA names the choices", "Restates prompt, fence-sits, states a fact"], ["B: Evidence and commentary", "4", "Specific evidence for every claim, every piece explained (RA: multiple choices)", "Summary, labels without explanation, no line of reasoning"], ["C: Sophistication", "1", "Significance, tensions, nuance, implications, vivid style, throughout", "\"Since the beginning of time,\" a quick \"some may argue,\" choices in isolation"]], 1),
  T("Row B levels", [["Points", "Looks like"], ["1", "General evidence, summary"], ["2", "Some specific evidence, some explanation, no line of reasoning"], ["3", "Specific evidence for all claims, explanation uneven"], ["4", "Every piece explained; in RA, how multiple choices serve the purpose"]], 1),
  T("RA body paragraph", [["Sentence", "Job", "Starts like"], ["Topic sentence", "What + why", "\"First, Banneker praises... in order to...\""], ["Evidence", "Where", "\"Take, for example, how...\""], ["Commentary (2+)", "How", "\"This exposes / highlights / evokes...\""], ["Closing", "Back to purpose", "\"All of this would move...\""]], 2),
 ],
 "cheat": [
  {"title": "RA thesis template", "kind": "list", "items": ["In the (genre) (title), (context), (author) (choice 1), (choice 2) and (choice 3) in order to (what the audience should understand), ultimately moving (audience) to (what they should do).", "Never \"to convey his message.\" Never \"ethos, pathos, logos.\" Never \"uses.\""]},
  {"title": "RA steps", "kind": "list", "items": ["TAG → command → conquer question (\"What...?\") → inform + persuade.", "Six pieces of evidence: 2 beginning, 2 middle, 2 end.", "Group by choice, not line by line. HOW, not WHAT.", "Glass slipper: abstract ideas, tie to purpose (metaphor), universal application. No question at the end."]},
  {"title": "Argument steps", "kind": "list", "items": ["Gut reaction, then REHUGO for both sides.", "Specific (S) evidence; argue the side with more of it.", "Thesis says why, not just agree or disagree.", "Counterargument: concede, then rebut or refute.", "Drop \"I think\"; formal register."]},
  {"title": "Mistakes to avoid", "kind": "list", "items": ["Vague choice in the thesis: name it exactly.", "Switching effects: one purpose through every paragraph.", "Topic sentence must match the paragraph; one job per paragraph.", "Fewer pieces of evidence, each analyzed; no lists of numbers.", "Commentary that says how, not \"a beautiful image.\"", "Label choices correctly; make \"this\" clear."]},
 ],
 "topicDeck": {"Rhetorical analysis essay": 2, "Argument essay": 3},
 "watch": [
  "(deck 1) Your class's essays and the AP exam use the same 6-point rubric for all three essays. The practice essays here split each essay into 5 boxes so you can check each part; that's a study aid, not how the rubric counts.",
  "(deck 1) The thesis can be more than one sentence if the sentences are together, and it can be anywhere. Your teacher's notes still say a thesis in the middle can throw off the line of reasoning, and one graded essay lost focus with a thesis split in two: keep it together, up front.",
  "(deck 2) The handout calls TAG \"Title, Author, Genre.\" The prep chart in the RA notes shows only \"T:\", \"A (Speaker):\" and \"G:\".",
  "(deck 2) The conquer question never mentions strategies. \"What strategies does Kincaid use?\" is the command, not the conquer question.",
  "(deck 3) The midterm format is from David: you choose a rhetorical analysis OR an argument essay. The time limit is VERIFY; the mock uses 40 minutes, about what the AP exam allows per essay.",
  "(deck 3) The 2013 \"ownership\" samples in your Midterm 2026 folder have no scores or reader comments. The cheat sheet calls RR, X and BBB the strong ones and P, F, L, B and WWW weaker from reading them against the 6-point rubric, and from the order the file lists them; the actual scores are VERIFY.",
  "(deck 4) These mistakes come from a student's review of their own graded essay. They are the most likely ways to lose Row B points on the midterm.",
 ]},
"unit-05-vocab": {
 "flows": [], "tables": [],
 "cheat": [{"title": "Look-alikes", "kind": "list", "items": ["Refute (prove wrong) vs. contradict (say the opposite) vs. rebut (push back).", "Reprove (scold gently) vs. vilify (attack abusively).", "Rescind (cancel a decision) vs. invalidate (take away its force) vs. preclude (prevent in advance).", "Multitude (many) vs. surfeit (too many).", "Populace (a nation's public) vs. inhabitants (people living in a place).", "Spurious (fake) vs. tenuous (weak) vs. trivial (unimportant)."]}],
 "topicDeck": {"Vocabulary": 1},
 "watch": [
  "(deck 1) The definitions come from your Vocabulary in the News list. The example sentences are written for this kit; the news quotes on your list stay in your doc.",
  "(deck 1) This list isn't in the midterm review. VERIFY whether vocabulary is on the midterm.",
 ]},
}

for d, g in G.items():
    watch = g.pop("watch")
    if d in CHEAT: g["cheat"] = CHEAT[d]
    json.dump(g, open(os.path.join(ROOT, "content", d, "guide.json"), "w"), indent=1, ensure_ascii=False)
    open(os.path.join(ROOT, "content", d, "watch.md"), "w").write("# Watch out\n\nNotes where your sources disagree, are easy to misread, or need checking. Each starts with the deck it belongs to.\n\n" + "\n".join("- " + w for w in watch) + "\n")
    print("wrote", d)
