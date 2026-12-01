const pptxgen = require('pptxgenjs');
const { applyTheme } = require('/root/.claude/skills/synced/67237147-2677-435f-bf45-63c3aab39769_26155ad3-0f01-4de8-9f09-f4d4bfc342c2/pptx/scripts/apply_theme.js');
const THEME = { name: "Change Green", headFontFace: "Cambria", bodyFontFace: "Calibri",
  colors: { dk1:"1F2328", lt1:"FFFFFF", dk2:"111418", lt2:"F4F6F8", accent1:"16A34A", accent2:"DC2626", accent3:"2563EB", accent4:"D97706", accent5:"7C3AED", accent6:"0F766E", hlink:"2563EB", folHlink:"7C3AED" } };
const pres = new pptxgen(); pres.layout = "LAYOUT_WIDE"; pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
pres.title = "Leading Change at Anthropic"; pres.author = "Varsine Hovhannisyan & Milena Asatryan";
const C = pres.SchemeColor;
let PAGE = 0; const _add = pres.addSlide.bind(pres);
pres.addSlide = (o) => { const sl = _add(o); PAGE++; sl.addText(String(PAGE), { x: 12.2, y: 7.0, w: 0.6, h: 0.3, fontSize: 10, color: "8B949E", align: "right", isTextBox: true, margin: 0 }); return sl; };
const TINT = { green:"EAF7EE", red:"FCEDEC", blue:"EAF0FC", yellow:"FDF6E3", gray:"F4F6F8", purple:"F1ECFD" };
const EDGE = { green:"9BD8B0", red:"F2B8B3", blue:"B5C8F2", yellow:"EED39A", gray:"D9DEE3", purple:"CDBDF6" };
pres.defineSlideMaster({ title: "DARK", background: { color: "111418" },
  objects: [ { text: { text: "Applied Management · Topic 6", options: { x: 0.6, y: 7.0, w: 6, h: 0.3, fontSize: 10, color: "8B949E" } } } ],
  });
pres.defineSlideMaster({ title: "LIGHT", background: { color: "FFFFFF" },
  objects: [ { text: { text: "Applied Management · Topic 6 · Anthropic case", options: { x: 0.6, y: 7.0, w: 7, h: 0.3, fontSize: 10, color: "8B949E" } } } ],
  });

function head(s, kicker, title, sub) {
  s.addText(kicker.toUpperCase(), { x: 0.6, y: 0.35, w: 12, h: 0.3, fontSize: 11, bold: true, color: C.accent1, charSpacing: 2, isTextBox: true, margin: 0 });
  s.addText(title, { x: 0.6, y: 0.65, w: 12.1, h: 0.75, fontSize: 30, bold: true, fontFace: "Cambria", color: C.text1, isTextBox: true, margin: 0 });
  if (sub) s.addText(sub, { x: 0.6, y: 1.42, w: 12.1, h: 0.55, fontSize: 15, color: "4B5563", isTextBox: true, margin: 0 });
}
function card(s, x, y, w, h, tone, title, body, opts = {}) {
  const runs = [];
  if (title) runs.push({ text: title, options: { bold: true, fontSize: opts.tsize || 16, color: "1F2328", breakLine: !!body } });
  if (Array.isArray(body)) body.forEach((b, i) => runs.push({ text: b, options: { bullet: true, fontSize: opts.size || 14, color: "1F2937", breakLine: i < body.length - 1 } }));
  else if (body) runs.push({ text: body, options: { fontSize: opts.size || 14, color: "1F2937" } });
  if (!runs.length) runs.push({ text: " ", options: { fontSize: 8 } });
  s.addText(runs, { shape: pres.shapes.ROUNDED_RECTANGLE, rectRadius: 0.08, x, y, w, h, fill: { color: TINT[tone] }, line: { color: EDGE[tone], width: 1 },
    valign: "top", margin: [8, 12, 8, 12], paraSpaceAfter: 4 });
}
function source(s, t) { s.addText(t, { x: 0.6, y: 6.62, w: 12, h: 0.3, fontSize: 10, italic: true, color: "6B7280", isTextBox: true, margin: 0 }); }
function divider(sec, part, title, sub) {
  const s = pres.addSlide({ masterName: "DARK", sectionTitle: sec });
  s.addText(part, { x: 0.9, y: 2.5, w: 10, h: 0.4, fontSize: 14, bold: true, color: "22C55E", charSpacing: 3, isTextBox: true, margin: 0 });
  s.addText(title, { x: 0.9, y: 2.95, w: 11, h: 1.2, fontSize: 40, bold: true, fontFace: "Cambria", color: "FFFFFF", isTextBox: true, margin: 0 });
  s.addText(sub, { x: 0.9, y: 4.2, w: 11, h: 0.5, fontSize: 18, color: "9CA3AF", isTextBox: true, margin: 0 });
  return s;
}
function model(sec, kicker, title, what, good, weak, anth, src, note) {
  const s = pres.addSlide({ masterName: "LIGHT", sectionTitle: sec });
  head(s, kicker, title, what);
  card(s, 0.6, 2.15, 5.95, 1.65, "green", "✅  Useful when", good);
  card(s, 6.75, 2.15, 5.95, 1.65, "red", "⚠️  Weak point", weak);
  card(s, 0.6, 4.0, 12.1, 2.45, "blue", "🔎  At Anthropic", anth, { size: 15 });
  source(s, src); s.addNotes(note); return s;
}

// 1 Title
pres.addSection({ title: "Opening" });
let s = pres.addSlide({ masterName: "DARK", sectionTitle: "Opening" });
s.addText("APPLIED MANAGEMENT COURSE · TOPIC 6", { x: 0.9, y: 1.6, w: 11, h: 0.4, fontSize: 14, bold: true, color: "22C55E", charSpacing: 3, isTextBox: true, margin: 0 });
s.addText("Leading Change at Anthropic", { x: 0.9, y: 2.1, w: 11.5, h: 0.9, fontSize: 44, bold: true, fontFace: "Cambria", color: "FFFFFF", isTextBox: true, margin: 0 });
s.addText("The hidden rule in Claude Fable 5, and how to manage resistance", { x: 0.9, y: 3.0, w: 11.5, h: 0.6, fontSize: 22, color: "D1D5DB", isTextBox: true, margin: 0 });
s.addText("Managing Organizational Change and Resistance", { shape: pres.shapes.ROUNDED_RECTANGLE, rectRadius: 0.08, x: 0.9, y: 3.95, w: 7.6, h: 0.6, fill: { color: "16261C" }, line: { color: "22C55E", width: 1 }, fontSize: 15, color: "BBF7D0", valign: "middle", margin: [0, 14, 0, 14] });
s.addText([{ text: "Presented by: ", options: { bold: true, color: "22C55E" } }, { text: "Varsine Hovhannisyan & Milena Asatryan", options: { color: "FFFFFF" } }], { x: 0.9, y: 4.9, w: 11, h: 0.45, fontSize: 16, isTextBox: true, margin: 0 });
s.addNotes("Hello. Our topic is change management. We chose one real organization, Anthropic, and one real change: a hidden rule in its new AI model, Claude Fable 5.");

// 2 Agenda
s = pres.addSlide({ masterName: "LIGHT", sectionTitle: "Opening" });
head(s, "Agenda", "Three Tasks, Three Parts", "The assignment has three tasks. Our presentation follows them in the same order.");
[["1", "green", "Why change management matters today", "Why managing change is important now, using Anthropic's situation."],
 ["2", "blue", "Every model: benefits and limits", "All models from class. For each: when it is useful and where it falls short."],
 ["3", "yellow", "Our choice of two models", "Which two models we choose, which one we use first, and what we do with it."]]
.forEach(([n, t, h, b], i) => { const x = 0.6 + i * 4.1;
  s.addText([{ text: n, options: { fontSize: 30, bold: true, color: "16A34A", breakLine: true } }, { text: h, options: { fontSize: 17, bold: true, color: "1F2328", breakLine: true } }, { text: b, options: { fontSize: 14, color: "374151" } }],
    { shape: pres.shapes.ROUNDED_RECTANGLE, rectRadius: 0.08, x, y: 2.3, w: 3.9, h: 2.6, fill: { color: TINT[t] }, line: { color: EDGE[t], width: 1 }, valign: "top", margin: [10, 14, 10, 14], paraSpaceAfter: 6 }); });
card(s, 0.6, 5.2, 12.1, 0.9, "gray", "", "Our organization: Anthropic, an AI company. Our change: a hidden restriction in its new model, Claude Fable 5 (June 2026).", { size: 15 });
s.addNotes("The assignment has three tasks. Part one: why change management matters. Part two: all models from class, with benefits and limits. Part three: our choice of two models.");

// 3 The case
s = pres.addSlide({ masterName: "LIGHT", sectionTitle: "Opening" });
head(s, "Our organization", "Anthropic and Its Change", "A real organization facing a specific change, step by step.");
[["1. The change", "blue", "Anthropic launched a new AI model, Claude Fable 5. It quietly gave weaker answers to people trying to train a rival AI."],
 ["2. The mistake", "red", "Users were not told. The rule was hidden, so nobody could prepare for it."],
 ["3. The reaction", "yellow", "Researchers found it. Critics called it \"shockingly hostile.\" Trust went down."],
 ["4. The response", "green", "Anthropic apologized and explained. It made the rule visible, but kept the rule."]]
.forEach(([h, t, b], i) => card(s, 0.6 + i * 3.05, 2.2, 2.9, 2.9, t, h, b, { size: 14 }));
card(s, 0.6, 5.3, 12.1, 1.1, "gray", "Planned or reactive change? (from class)", "The product change was planned. But the communication was reactive: Anthropic explained only after people found the problem.", { size: 14 });
source(s, "Source: Engadget (June 11, 2026), citing Anthropic's statement to Wired.");
s.addNotes("Anthropic is the company behind Claude. In June 2026 its new model, Claude Fable 5, had a hidden rule. It gave weaker answers to people who were trying to train a rival AI. Users were not told. Researchers found it and were angry. Anthropic apologized, explained, and made the rule visible, but it kept the rule. In class we learned planned versus reactive change: the product change was planned, but the communication was reactive.");

// 4 Part 1
pres.addSection({ title: "Part 1 - Why it matters" });
divider("Part 1 - Why it matters", "PART 1", "Why Change Management Matters Today", "Shown through Anthropic's situation");

// 5 Why it matters
s = pres.addSlide({ masterName: "LIGHT", sectionTitle: "Part 1 - Why it matters" });
head(s, "Why it matters", "Good Change Management Pays Off", "Today, companies change fast, and customers react fast. How you manage a change decides if people accept it.");
s.addText([{ text: "7×", options: { fontSize: 72, bold: true, fontFace: "Cambria", color: "22C55E", breakLine: true } }, { text: "more likely to reach goals with excellent change management (88%) than with poor change management (13%).", options: { fontSize: 14, color: "E5E7EB" } }],
  { shape: pres.shapes.ROUNDED_RECTANGLE, rectRadius: 0.08, x: 0.6, y: 2.2, w: 4.2, h: 3.0, fill: { color: "111418" }, line: { color: "111418" }, valign: "top", margin: [8, 14, 8, 14] });
card(s, 5.0, 2.2, 7.7, 1.4, "yellow", "A common myth", "\"70% of changes fail\" is a famous number, but it comes from a 1990 estimate about one method. The 7× result is better supported (Prosci, 2,600+ practitioners).", { size: 14 });
card(s, 5.0, 3.8, 7.7, 1.4, "red", "What was at stake for Anthropic", ["Its reputation as the safety-focused, more ethical AI company", "The trust of researchers who pay to use Claude"], { size: 14 });
card(s, 0.6, 5.4, 12.1, 1.0, "green", "Main lesson", "When the people affected by a change are your own customers, a hidden change hurts trust. Trust is hard to win back.", { size: 14 });
source(s, "Sources: Prosci, Best Practices in Change Management research; Hammer & Champy (1990).");
s.addNotes("Why does change management matter today? Prosci research shows that projects with excellent change management are about seven times more likely to reach their goals. Eighty-eight percent versus thirteen percent. The famous seventy percent failure number is a myth from 1990. For Anthropic, two things were at stake: its reputation as an ethical AI company, and the trust of researchers who pay for Claude.");

// 6 Challenges
s = pres.addSlide({ masterName: "LIGHT", sectionTitle: "Part 1 - Why it matters" });
head(s, "Key challenges from class", "Which Change Challenges Appeared?", "In class we learned five common challenges. Four of them are visible in the Anthropic case.");
[["Resistance to change", "red", "Researchers pushed back in public as soon as they found the rule."],
 ["Communication gaps", "yellow", "The rule was hidden. No message came before the launch."],
 ["Cultural barriers", "purple", "A hidden rule does not fit Anthropic's own \"ethical, open\" image."],
 ["Low engagement", "blue", "Researchers were not asked or involved before the change."]]
.forEach(([h, t, b], i) => card(s, 0.6 + (i % 2) * 6.15, 2.2 + Math.floor(i / 2) * 1.75, 5.95, 1.55, t, h, b));
card(s, 0.6, 5.75, 12.1, 0.75, "green", "", "How class says to fix them: explain the reason, involve people early, communicate clearly, and listen to feedback.", { size: 14 });
s.addNotes("In class we learned five challenges: resistance, communication gaps, leadership and resource misalignment, cultural barriers, and low engagement. In the Anthropic case we can clearly see four of them.");

// Part 2
pres.addSection({ title: "Part 2 - Models" });
divider("Part 2 - Models", "PART 2", "The Models: Benefits and Limits", "Every model from class, applied to Anthropic");
const SEC = "Part 2 - Models";
model(SEC, "Maurer's 3 levels of resistance", "Why Do People Resist?",
  "People resist for one of three reasons: Level 1 \"I don't get it\", Level 2 \"I don't like it\", Level 3 \"I don't trust you\".",
  "You need to understand WHY people resist, so you choose the right answer.", "It tells you the reason, but not the exact steps to fix it.",
  ["Researchers reached Level 3 fast: \"I don't trust you.\" A hidden rule feels like a trick.", "Level 3 cannot be fixed with more explanation. Only rebuilding trust works. Anthropic's apology was a first step."],
  "Framework: Maurer's 3 Levels of Resistance (class materials).", "Maurer says people resist for three reasons. They don't understand, they don't like the change, or they don't trust the leader. At Anthropic, researchers jumped to level three, no trust.");
model(SEC, "Lewin's change model", "Unfreeze, Change, Refreeze",
  "Three steps: prepare people (Unfreeze), make the change (Change), make it the new normal (Refreeze).",
  "You need a simple plan that everyone understands quickly.", "Real change is messy. The steps often overlap or go back.",
  ["Unfreeze was skipped: nobody was prepared, the rule was hidden.", "Refreeze came late: after the apology, the rule became visible and clear for the future."],
  "Framework: Kurt Lewin's Change Model (class materials).", "Lewin has three steps: unfreeze, change, refreeze. Anthropic skipped unfreeze. It refroze later, when it made the rule visible.");
model(SEC, "Kotter's 8 steps", "A Full Checklist, In Order",
  "1 Urgency · 2 Guiding team · 3 Vision · 4 Communicate · 5 Enable action · 6 Short-term wins · 7 Don't let up · 8 Make it stick.",
  "The change is big and needs support from many people.", "It is slow. If you skip steps, the model stops working.",
  ["Steps 1–4 were skipped: no urgency, no vision, no communication before launch.", "The quick public statement was like Step 7 (\"don't let up\"): Anthropic did not let the problem grow."],
  "Framework: Kotter's 8-Step Process (class materials).", "Kotter gives eight steps in order. Anthropic skipped the first four steps. Later it reacted quickly, which is close to step seven.");
model(SEC, "ADKAR model (Prosci)", "Five Steps for Each Person",
  "Awareness (why) → Desire (I want it) → Knowledge (how) → Ability (I can do it) → Reinforcement (it stays).",
  "You want to find where ONE person or team is stuck.", "Checking five steps for every user is hard with millions of users.",
  ["No Awareness: researchers did not know the rule existed.", "The public statement gave Awareness late. The visible rule now works as Reinforcement."],
  "Framework: ADKAR Model, Prosci (class materials).", "ADKAR has five steps for one person. Researchers had no awareness. Anthropic gave awareness later, and the visible rule now reinforces it.");
// complex change
s = pres.addSlide({ masterName: "LIGHT", sectionTitle: SEC });
head(s, "Managing complex change", "Five Things Every Change Needs", "If one is missing, a specific problem appears.");
[["Vision", "Confusion"], ["Skills", "Anxiety"], ["Incentives", "Resistance"], ["Resources", "Frustration"], ["Action plan", "False starts"]]
.forEach(([a, b], i) => { const x = 0.6 + i * 2.45; card(s, x, 2.15, 2.3, 1.35, i === 0 || i === 4 ? "red" : "gray", "No " + a.toLowerCase(), "→ " + b, { size: 15 }); });
card(s, 0.6, 3.7, 5.95, 1.15, "green", "✅  Useful when", "You want a quick check: is anything missing before we start?", { size: 14 });
card(s, 6.75, 3.7, 5.95, 1.15, "red", "⚠️  Weak point", "It shows what is missing, but not the order of the work.", { size: 14 });
card(s, 0.6, 5.0, 12.1, 1.45, "blue", "🔎  At Anthropic", ["No shared vision for users → confusion (\"why are my answers weaker?\").", "No communication plan → a false start, then a public apology."], { size: 15 });
source(s, "Framework: Key success factors for managing complex change (class materials).");
s.addNotes("A complex change needs vision, skills, incentives, resources, and an action plan. If vision is missing, people are confused. If the action plan is missing, you get false starts. At Anthropic, users had no vision of the change and there was no communication plan.");
model(SEC, "Change kaleidoscope (Balogun & Hope Hailey)", "Look at the Situation First",
  "Eight questions about the situation: Time, Scope, Preserve, Diversity, Capability, Capacity, Readiness, Power.",
  "You must choose HOW to run a change in a specific situation.", "It helps you think, but it does not give a ready plan.",
  ["Readiness was low: researchers did not expect a rule like this.", "Diversity: business customers and individual researchers need different messages and fixes."],
  "Framework: Change Kaleidoscope, Balogun & Hope Hailey (class materials).", "The kaleidoscope asks eight questions about the situation. For Anthropic, readiness was low, and different user groups needed different messages.");
// change equation
s = pres.addSlide({ masterName: "LIGHT", sectionTitle: SEC });
head(s, "Change equation", "D + V + S + B  >  R", "A change wins only when these four together are much stronger than resistance.");
[["D", "Dissatisfaction", "with today"], ["V", "Vision", "of a better future"], ["S", "Steps", "first effective steps"], ["B", "Belief", "in a good outcome"], ["R", "Resistance", "what people feel against"]]
.forEach(([l, t, b], i) => { const x = 0.6 + i * 2.45;
  s.addText([{ text: l, options: { fontSize: 28, bold: true, color: i === 4 ? "DC2626" : "16A34A", breakLine: true } }, { text: t, options: { fontSize: 14, bold: true, color: "1F2937", breakLine: true } }, { text: b, options: { fontSize: 12, color: "4B5563" } }],
    { shape: pres.shapes.ROUNDED_RECTANGLE, rectRadius: 0.08, x, y: 2.15, w: 2.3, h: 1.45, fill: { color: i === 4 ? "FCEDEC" : "EAF7EE" }, line: { color: i === 4 ? "F2B8B3" : "9BD8B0", width: 1 }, align: "center", valign: "middle", margin: 2 }); });
card(s, 0.6, 3.8, 5.95, 1.05, "green", "✅  Useful when", "You want a fast check before a launch.", { size: 14 });
card(s, 6.75, 3.8, 5.95, 1.05, "red", "⚠️  Weak point", "It uses rough feelings, not hard data.", { size: 14 });
card(s, 0.6, 5.0, 12.1, 1.45, "blue", "🔎  At Anthropic", ["Users had no D (they were happy before), no V and no S. So R was much bigger.", "The apology and the visible rule added V and S, but B (trust) is still growing back."], { size: 15 });
source(s, "Framework: Change Equation, Beckhard et al. (class materials).");
s.addNotes("The change equation says dissatisfaction plus vision plus first steps plus belief must be much bigger than resistance. Anthropic's users had none of these at the start, so resistance was bigger.");
// force field
s = pres.addSlide({ masterName: "LIGHT", sectionTitle: SEC });
head(s, "Force-field analysis", "Forces For and Against the Change", "List the forces on both sides. Then make the forces against weaker.");
card(s, 0.6, 2.15, 4.6, 2.3, "green", "Forces FOR the rule", ["Stop rivals from using Claude to train their AI", "Fits Anthropic's focus on safety"], { size: 14 });
s.addText("The hidden rule in Fable 5", { shape: pres.shapes.ROUNDED_RECTANGLE, rectRadius: 0.08, x: 5.4, y: 2.75, w: 2.5, h: 1.1, fill: { color: "111418" }, line: { color: "111418" }, fontSize: 14, bold: true, color: "FFFFFF", align: "center", valign: "middle", margin: 4 });
card(s, 8.1, 2.15, 4.6, 2.3, "red", "Forces AGAINST", ["Researchers' anger and lost trust", "The rule was hidden", "Conflict with the \"ethical lab\" image"], { size: 14 });
card(s, 0.6, 4.6, 5.95, 1.0, "green", "✅  Useful when", "You want to see which side is stronger.", { size: 14 });
card(s, 6.75, 4.6, 5.95, 1.0, "red", "⚠️  Weak point", "The strength of each force is a guess.", { size: 14 });
card(s, 0.6, 5.75, 12.1, 0.75, "blue", "", "🔎 At Anthropic: making the rule visible removed one force against (\"it was hidden\").", { size: 15 });
source(s, "Framework: Force-Field Analysis (class materials).");
s.addNotes("Force-field analysis lists forces for and against a change. For the rule: protection from rivals and safety. Against: anger, the fact that it was hidden, and the conflict with the ethical image. Making the rule visible removed one force against.");
model(SEC, "McKinsey 7S framework", "Do All Parts of the Company Agree?",
  "Hard S: Strategy, Structure, Systems. Soft S: Style, Staff, Skills. Shared Values in the center.",
  "You want to check if a change fits the WHOLE company.", "It shows what does not fit, but not what to fix first.",
  ["Systems (a hidden rule inside the model) did not match Shared Values (\"open, ethical, researcher-friendly\").", "Making the rule visible brought Systems closer to Shared Values again."],
  "Framework: McKinsey 7S, Waterman & Peters (class materials).", "7S checks seven parts of a company. At Anthropic, the system, a hidden rule, did not match the shared values. The visible rule fixed part of this.");
// summary table
s = pres.addSlide({ masterName: "LIGHT", sectionTitle: SEC });
head(s, "Quick reference", "All Models, Side by Side", null);
const rows = [["Model", "Best for", "Main limit"],
 ["Maurer's 3 levels", "Finding WHY people resist", "Does not give the fix"],
 ["Lewin", "A simple shared plan", "Real change is messier"],
 ["Kotter's 8 steps", "Big changes that need wide support", "Slow; skipping steps breaks it"],
 ["ADKAR", "One person or team's readiness", "Hard with millions of users"],
 ["Complex change (5 factors)", "Checking what is missing", "No order of work"],
 ["Change kaleidoscope", "Reading the situation first", "Not a ready plan"],
 ["Change equation", "A fast check before launch", "Rough feelings, not data"],
 ["Force-field analysis", "Comparing forces for and against", "Force strength is a guess"],
 ["McKinsey 7S", "Whole-company fit", "Does not say what to fix first"]];
s.addTable(rows.map((r, i) => r.map(c => ({ text: c, options: i === 0 ? { bold: true, color: "FFFFFF", fill: { color: "111418" } } : { color: "1F2937", fill: { color: i % 2 ? "FFFFFF" : "F4F6F8" } } }))),
  { x: 0.6, y: 1.55, w: 12.1, colW: [3.3, 4.6, 4.2], fontSize: 13, rowH: 0.47, border: { type: "solid", pt: 0.5, color: "D9DEE3" }, margin: 0.06 });
s.addNotes("Here are all nine models in one table: what each is best for and its main limit.");

// Part 3
pres.addSection({ title: "Part 3 - Our choice" });
divider("Part 3 - Our choice", "PART 3", "Our Choice of Two Models", "If we could use only two");
s = pres.addSlide({ masterName: "LIGHT", sectionTitle: "Part 3 - Our choice" });
head(s, "Our pick", "First Diagnose, Then Act", "We choose two models: one to find the problem, one to plan the action.");
[["1st", "red", "Maurer's 3 levels", "Why first: it names the real problem. At Anthropic it is Level 3, lost trust. We must know this before we plan anything.", "What we do: ask the affected researchers what they feel: \"I don't get it\", \"I don't like it\" or \"I don't trust you\"."],
 ["2nd", "green", "Kotter's 8 steps", "Why second: once we know the problem, Kotter gives a full plan in the right order.", "What we do: follow the steps for the next change, starting with communication BEFORE launch."]]
.forEach(([n, t, h, a, b], i) => { const x = 0.6 + i * 6.15;
  s.addText([{ text: n + "   ", options: { fontSize: 18, bold: true, color: t === "red" ? "DC2626" : "16A34A" } }, { text: h, options: { fontSize: 20, bold: true, fontFace: "Cambria", color: "1F2328", breakLine: true } }, { text: a, options: { fontSize: 15, color: "1F2937", breakLine: true } }, { text: b, options: { fontSize: 15, color: "1F2937" } }],
    { shape: pres.shapes.ROUNDED_RECTANGLE, rectRadius: 0.08, x, y: 2.2, w: 5.95, h: 3.55, fill: { color: TINT[t] }, line: { color: EDGE[t], width: 1 }, valign: "top", margin: [12, 16, 12, 16], paraSpaceAfter: 10 }); });
card(s, 0.6, 5.9, 12.1, 0.6, "gray", "", "Why not Kotter first? A good plan for the wrong problem only repeats the mistake faster.", { size: 14 });
s.addNotes("If we could use only two models, we choose Maurer first and Kotter second. Maurer helps us find the real problem: at Anthropic it is lost trust, level three. Then Kotter gives a full plan in the right order. We would not start with Kotter, because a good plan for the wrong problem repeats the mistake.");
s = pres.addSlide({ masterName: "LIGHT", sectionTitle: "Part 3 - Our choice" });
head(s, "Our plan", "What Anthropic Should Do Next", "Three simple steps for the next big change.");
[["STEP 1", "red", "Maurer check", "Before any new rule, ask: will users say \"I don't get it\", \"I don't like it\" or \"I don't trust you\"?"],
 ["STEP 2", "yellow", "Kotter steps 1–4", "Explain WHY the rule is needed. Build a team with researcher voices. Share the vision before launch."],
 ["STEP 3", "green", "Kotter steps 5–8", "Launch openly. Show early wins. Keep talking. Make clear rules the normal way of working."]]
.forEach(([n, t, h, b], i) => card(s, 0.6 + i * 4.1, 2.2, 3.9, 2.9, t, n + " · " + h, b, { size: 15, tsize: 17 }));
card(s, 0.6, 5.3, 12.1, 1.15, "blue", "One-line summary", "Tell people about a change BEFORE they find it. With your own customers, a hidden change costs more trust than an honest, early message.", { size: 15 });
s.addNotes("Our plan has three steps. First, a Maurer check before any new rule. Second, Kotter steps one to four: explain why, build a team, share the vision before launch. Third, Kotter steps five to eight: launch openly, show early wins, keep talking, and make it normal.");

// Conclusion
pres.addSection({ title: "Closing" });
s = pres.addSlide({ masterName: "DARK", sectionTitle: "Closing" });
s.addText("CONCLUSION", { x: 0.9, y: 0.9, w: 11, h: 0.4, fontSize: 14, bold: true, color: "22C55E", charSpacing: 3, isTextBox: true, margin: 0 });
s.addText("Even an AI company faces the oldest problem in management", { x: 0.9, y: 1.35, w: 11.5, h: 1.2, fontSize: 32, bold: true, fontFace: "Cambria", color: "FFFFFF", isTextBox: true, margin: 0 });
[["What went wrong", "The change reached users before any explanation. Trust dropped (Maurer Level 3)."],
 ["What went right", "Anthropic apologized fast, explained, and made the rule visible."],
 ["What to remember", "Excellent change management makes success about 7 times more likely."]]
.forEach(([h, b], i) => { const x = 0.9 + i * 3.95;
  s.addText([{ text: h, options: { bold: true, fontSize: 17, color: i === 0 ? "FCA5A5" : "86EFAC", breakLine: true } }, { text: b, options: { fontSize: 15, color: "E5E7EB" } }],
    { shape: pres.shapes.ROUNDED_RECTANGLE, rectRadius: 0.08, x, y: 3.0, w: 3.75, h: 2.6, fill: { color: "1A2128" }, line: { color: i === 0 ? "DC2626" : "22C55E", width: 1 }, valign: "top", margin: [12, 14, 12, 14], paraSpaceAfter: 6 }); });
s.addNotes("To conclude: the change reached users before any explanation, so trust dropped. Anthropic then reacted well: it apologized, explained, and made the rule visible. Remember: excellent change management makes success about seven times more likely. Thank you.");

// Appendix contrast
s = pres.addSlide({ masterName: "LIGHT", sectionTitle: "Closing" });
head(s, "Appendix · contrast case", "Another 2026 Example: Higgsfield AI", "Not our main case. A short contrast to show the cost of silence.");
card(s, 0.6, 2.2, 5.95, 2.6, "red", "What happened (Feb 2026)", "The AI video startup posted on X that its tool had \"ended\" the jobs of more than 20 creative professionals. Its own users (artists, creators) reacted strongly. The post was deleted. No apology or statement followed.", { size: 14 });
card(s, 6.75, 2.2, 5.95, 2.6, "green", "Lesson by comparison", ["Higgsfield: silence → no Refreeze, trust not repaired", "Anthropic: apology + visible rule → partial repair", "Silence is the worst option when the affected people are your customers"], { size: 14 });
source(s, "Source: The Register (Feb 6, 2026).");
s.addNotes("This is only an appendix. Higgsfield AI had a similar trust problem but chose silence. Compared to that, Anthropic's apology was the better choice.");

// References
s = pres.addSlide({ masterName: "LIGHT", sectionTitle: "Closing" });
head(s, "Sources", "References", null);
s.addText([
 "Engadget, S. Dent (June 11, 2026). Anthropic walks back policy that could have \"sabotaged\" AI researchers using Claude (citing Anthropic's statement to Wired).",
 "Prosci. The Correlation Between Change Management and Project Success (Best Practices in Change Management research).",
 "Hammer, M. & Champy, J. (1990/1993). Reengineering the Corporation.",
 "Fred R. David, Strategic Management: Concepts and Cases, 13th ed.",
 "Applied Management Course lecture materials, Topic 6 (M. Arakelyan).",
 "Appendix: The Register, T. Claburn (Feb 6, 2026). AI video startup boasts it \"ended\" jobs, gets backlash."
].map((t, i, a) => ({ text: t, options: { bullet: true, breakLine: i < a.length - 1 } })), { x: 0.6, y: 1.6, w: 12.1, h: 4.8, fontSize: 15, color: "1F2937", valign: "top", paraSpaceAfter: 10, isTextBox: true, margin: 0 });

// 3b Video (embedded, plays from USB)
s = pres.addSlide({ masterName: "DARK", sectionTitle: "Closing" });
s.addText("Our Video", { x: 0.6, y: 0.3, w: 12, h: 0.5, fontSize: 24, bold: true, fontFace: "Cambria", color: "FFFFFF", isTextBox: true, margin: 0 });
s.addMedia({ type: "video", path: "topic6_video.mp4", cover: "data:image/jpeg;base64," + require("fs").readFileSync("topic6_video_cover.jpg").toString("base64"), x: 1.55, y: 0.95, w: 10.23, h: 5.75 });
s.addText("▶ Click the video to play", { x: 6.7, y: 0.35, w: 6.1, h: 0.4, fontSize: 13, color: "C9D1D9", align: "right", isTextBox: true, margin: 0 });
s.addNotes("Click the video to play it.");

(async () => { await pres.writeFile({ fileName: "ChangeManagement_Anthropic_Topic6_v2.pptx" }); await applyTheme("ChangeManagement_Anthropic_Topic6_v2.pptx", THEME); console.log("done"); })();
