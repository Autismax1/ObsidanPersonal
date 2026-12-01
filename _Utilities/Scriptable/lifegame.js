// LifeGame für Scriptable. Die Einstiegs-Skripte laden diese Datei per importModule aus dem Vault,
// so kommen Updates einfach per FIT-Sync aufs Gerät. Anleitung: _Utilities/Kurzbefehle/00 Einrichtung.md

const BOOKMARK = "Vault";
const SOURCES = ["🍳 selbst", "📦 Mealprep", "🍽️ auswärts", "🛵 Lieferung", "🎉 eingeladen", "🍫 Snack"];
const MACROS = ["kcal", "protein", "kh", "fett", "ballaststoffe"];
const META = ["marke", "packung", "portionen", "ernaehrung", "nova", "nutriscore", "bild"];
const GOAL_KCAL = 2500, GOAL_PROTEIN = 120;

class Cancel extends Error {}

// ---------- reine Helfer (ohne Scriptable, in Node testbar) ----------
const esc = s => s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
const num = v => { const n = parseFloat(String(v ?? "").replace(",", ".")); return isNaN(n) ? 0 : n; };
const fmt = n => String(Math.round(n * 10) / 10);

function getProp(text, key) {
  const fm = (text.match(/^---\n([\s\S]*?)\n---/) || [, ""])[1];
  const m = fm.match(new RegExp("^" + esc(key) + ":[ \\t]*(.*)$", "m"));
  if (!m) return null;
  const v = m[1].trim();
  if (/^".*"$/.test(v)) { try { return JSON.parse(v); } catch (e) {} }
  return v;
}

function setProp(text, key, value) {
  const line = `${key}: ${value}`;
  const m = text.match(/^---\n([\s\S]*?)\n---/);
  if (!m) return `---\n${line}\n---\n` + text;
  const re = new RegExp("^" + esc(key) + ":.*(?:\\n[ \\t]+- .*)*$", "m");
  const fm = re.test(m[1]) ? m[1].replace(re, () => line) : m[1] + "\n" + line;
  return text.replace(m[0], () => `---\n${fm}\n---`);
}

// Neue Essens-Zeile ans Ende des Abschnitts 🍽️ Essen (direkt vor 🌙 Prep).
function insertMeal(text, line) {
  const i = text.search(/\n+## 🌙/);
  if (i < 0) return text.replace(/\n*$/, "\n" + line + "\n");
  return text.slice(0, i) + "\n" + line + "\n" + text.slice(i).replace(/^\n+/, "\n");
}

function medal(kcal, protein) {
  if (kcal >= GOAL_KCAL && protein >= GOAL_PROTEIN) return "💎";
  if (kcal >= 2500) return "🥇";
  if (kcal >= 2000) return "🥈";
  if (kcal >= 1500) return "🥉";
  return "";
}

const essenOk = t => num(getProp(t, "kcal")) >= 1500 || getProp(t, "freeze_essen") === "true";
const lernenOk = t => num(getProp(t, "studium_min")) >= 25 || getProp(t, "freeze_studium") === "true";

// notes[0] = heute, notes[1] = gestern, … (null = keine Note). Heute zählt erst, wenn erfüllt.
function streak(notes, ok) {
  let i = notes[0] && ok(notes[0]) ? 0 : 1, n = 0;
  for (; i < notes.length && notes[i] && ok(notes[i]); i++) n++;
  return n;
}

// Unterschiede für die Anzeige (Bild-URL wird still mit aktualisiert).
function diff(text, vals, meta = {}) {
  const n = MACROS.filter(k => vals[k] !== undefined && num(getProp(text, k)) !== vals[k])
    .map(k => `${k}: ${getProp(text, k) || "—"} → ${fmt(vals[k])}`);
  const m = Object.keys(meta).filter(k => k !== "bild" && (getProp(text, k) || "") !== String(meta[k]))
    .map(k => `${k}: ${getProp(text, k) || "—"} → ${meta[k]}`);
  return [...n, ...m];
}

// Packungsgröße in g aus Texten wie "225g", "500 g", "1,5 kg", "500 ml" (ml ≈ g). 0 = unbekannt.
function packG(s) {
  const m = String(s ?? "").replace(",", ".").match(/(\d+(?:\.\d+)?)\s*(kg|g|ml|cl|l)\b/i);
  if (!m) return num(s);
  return parseFloat(m[1]) * ({ kg: 1000, l: 1000, cl: 10 }[m[2].toLowerCase()] || 1);
}

// Gramm pro Portion aus packung ÷ portionen (Zutaten-Note). 0 = unbekannt.
function portionG(text) {
  const g = packG(getProp(text, "packung")), n = num(getProp(text, "portionen"));
  return g > 0 && n > 0 ? g / n : 0;
}

// Infozeile für den Gramm-Dialog: "Packung 225 g · 3 Portionen à 75 g".
function packInfo(text) {
  const g = packG(getProp(text, "packung")), n = num(getProp(text, "portionen"));
  if (!g) return "";
  return `Packung ${fmt(g)} g` + (n > 0 ? ` · ${fmt(n)} Portionen à ${fmt(g / n)} g` : "");
}

const isBarcode = s => /^\d{8,14}$/.test(String(s ?? "").trim());

function setImage(text, url) {
  const line = `![Produkt|120](${url})`, re = /^!\[Produkt\|120\]\(.*\)$/m;
  if (re.test(text)) return text.replace(re, () => line);
  const i = text.indexOf("\n## Notizen");
  return i < 0 ? text.replace(/\n*$/, "\n\n" + line + "\n") : text.slice(0, i) + "\n" + line + "\n" + text.slice(i);
}

function applyInfo(text, vals, meta = {}, code) {
  for (const k of Object.keys(vals)) text = setProp(text, k, fmt(vals[k]));
  for (const [k, v] of Object.entries(meta)) text = setProp(text, k, k === "nova" || k === "portionen" ? v : JSON.stringify(v));
  if (code) text = setProp(text, "barcode", JSON.stringify(code));
  if (meta.bild) text = setImage(text, meta.bild);
  return text;
}

function diet(tags) {
  if (tags.includes("en:vegan")) return "vegan";
  if (tags.includes("en:vegetarian")) return "vegetarisch";
  if (tags.includes("en:non-vegetarian")) return "nicht vegetarisch";
  return "";
}

function parseOff(json) {
  if (!json || json.status !== 1 || !json.product) return null;
  const n = json.product.nutriments || {};
  const vals = { kcal: n["energy-kcal_100g"], protein: n.proteins_100g, kh: n.carbohydrates_100g, fett: n.fat_100g, ballaststoffe: n.fiber_100g };
  for (const k of MACROS) vals[k] = Number(fmt(num(vals[k])));
  const p = json.product;
  const meta = {
    marke: (p.brands || "").split(",")[0].trim(),
    packung: (p.quantity || "").trim(),
    portionen: "",
    ernaehrung: diet([...(p.ingredients_analysis_tags || []), ...(p.labels_tags || [])]),
    nova: p.nova_group ? String(p.nova_group) : "",
    nutriscore: /^[a-e]$/.test(p.nutriscore_grade || "") ? p.nutriscore_grade.toUpperCase() : "",
    bild: p.image_front_small_url || "",
  };
  const pg = packG(meta.packung), sg = num(p.serving_quantity);
  if (pg > 0 && sg > 0 && pg / sg >= 1) meta.portionen = fmt(Math.round(pg / sg * 10) / 10);
  for (const k of META) if (!meta[k]) delete meta[k];
  return { name: p.product_name || "", vals, meta };
}

// Antwort von „Modell verwenden“: JSON, evtl. in ```-Blöcken oder mit Text drumherum.
function parseJsonVals(text) {
  const m = String(text ?? "").match(/\{[\s\S]*\}/);
  if (!m) return null;
  let o;
  try { o = JSON.parse(m[0]); } catch (e) { return null; }
  return Object.fromEntries(MACROS.map(k => [k, Number(fmt(num(o[k])))]));
}

// Daily Notes liegen in Jahresordnern: _Daily/2026/2026-11-30.md
const dailyPath = date => `_Daily/${date.slice(0, 4)}/${date}.md`;

function dateStr(offset = 0, now = new Date()) {
  const d = new Date(now.getFullYear(), now.getMonth(), now.getDate() + offset);
  return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
}

const cleanName = s => s.replace(/[\\/:*?"<>|#^[\]]/g, "").trim();


// ---------- Runs: Würfeln und Beenden (reine Helfer) ----------
const unq = v => v.replace(/^"(.*)"$/, "$1");

// Liste aus Frontmatter, egal ob `key: ["a"]` oder Block-Liste mit `  - a`.
function getList(text, key) {
  const fm = (text.match(/^---\n([\s\S]*?)\n---/) || [, ""])[1];
  const m = fm.match(new RegExp("^" + esc(key) + ":[ \\t]*(.*)((?:\\n[ \\t]+- .*)*)", "m"));
  if (!m) return [];
  if (m[2]) return m[2].split("\n").filter(Boolean).map(l => unq(l.replace(/^[ \t]+- /, "").trim()));
  const v = m[1].trim();
  if (v.startsWith("[")) {
    try { return JSON.parse(v); } catch (e) { return v.slice(1, -1).split(",").map(x => unq(x.trim())).filter(Boolean); }
  }
  return v ? [unq(v)] : [];
}

function section(text, startRe, endRe) {
  const i = text.search(startRe);
  if (i < 0) return "";
  const nl = text.indexOf("\n", i);
  const rest = nl < 0 ? "" : text.slice(nl + 1), j = rest.search(endRe);
  return j < 0 ? rest : rest.slice(0, j);
}

// Würfeltabellen aus der Bereichs-Notiz: d20 = nummerierte Liste in den Spalten unter „🎲 Runs“, Mutatoren = Liste unter „Wochen-Mutator“.
function parseDice(text) {
  const runs = section(text, /^## 🎲 Runs/m, /^### Wochen-Mutator/m);
  const cols = section(runs, /^%% col-start %%/m, /^%% col-end %%/m);
  const list = s => [...s.matchAll(/^(\d+)\. (.+)$/gm)].map(m => ({ n: +m[1], text: m[2].trim() }));
  return { d20: list(cols), mutators: list(section(text, /^### Wochen-Mutator/m, /^## /m)) };
}

const rarity = n => n <= 12 ? "⚪" : n <= 18 ? "🔵" : "🟡";

function draft(entries, k, rng) {
  const a = entries.slice();
  for (let i = 0; i < Math.min(k, a.length); i++) {
    const j = i + Math.floor(rng() * (a.length - i));
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a.slice(0, k);
}

// Nächste Prüfung bekommt 3 Seiten, die zweitnächste 2, alle anderen 1. Ohne Termine alle gleich.
function subjectWeights(mods, today) {
  const dated = mods.filter(m => /^\d{4}-\d{2}-\d{2}/.test(m.pruefung || "") && m.pruefung >= today)
    .sort((a, b) => a.pruefung < b.pruefung ? -1 : 1);
  const rest = mods.filter(m => !dated.includes(m));
  return [...dated.map((m, i) => ({ ...m, w: [3, 2][i] ?? 1 })), ...rest.map(m => ({ ...m, w: 1 }))];
}

function weightedPick(items, rng) {
  let r = rng() * items.reduce((s, x) => s + x.w, 0);
  for (const x of items) if ((r -= x.w) < 0) return x;
  return items[items.length - 1];
}

function isoWeek(ds) {
  const [y, m, d] = ds.split("-").map(Number);
  const t = new Date(Date.UTC(y, m - 1, d));
  t.setUTCDate(t.getUTCDate() + 4 - (t.getUTCDay() || 7));
  const w = Math.ceil(((t - Date.UTC(t.getUTCFullYear(), 0, 1)) / 86400000 + 1) / 7);
  return `${t.getUTCFullYear()}-W${String(w).padStart(2, "0")}`;
}

function rerollsUsed(runTexts, area, week) {
  return runTexts.filter(t => getProp(t, "reroll") === "true" && (getProp(t, "bereich") || "").includes(area)
    && /^\d{4}-\d{2}-\d{2}/.test(getProp(t, "datum") || "") && isoWeek(getProp(t, "datum")) === week).length;
}

const hhmm = d => `${String(d.getHours()).padStart(2, "0")}:${String(d.getMinutes()).padStart(2, "0")}`;

function minutesBetween(start, end) {
  const toMin = s => { const m = /^(\d{1,2}):(\d{2})/.exec(s || ""); return m ? +m[1] * 60 + +m[2] : null; };
  const a = toMin(start), b = toMin(end);
  if (a === null || b === null) return 0;
  return (b - a + 1440) % 1440;
}

const RATINGS = ["💀 Bad", "😐 Ok", "👍 Gut", "🌟 Godrun"];

// ---------- Dateien (Scriptable) ----------
function root() {
  const f = FileManager.local();
  if (!f.bookmarkExists(BOOKMARK)) throw new Error('Kein Datei-Lesezeichen "Vault". Scriptable → Einstellungen → Datei-Lesezeichen → Vault-Ordner wählen, Name: Vault');
  return f.bookmarkedPath(BOOKMARK);
}
const abs = rel => FileManager.local().joinPath(root(), rel);
const exists = rel => FileManager.local().fileExists(abs(rel));
const read = rel => FileManager.local().readString(abs(rel));
// Git synct keine leeren Ordner (z. B. _Daily), darum fehlende Ordner vorher anlegen.
function write(rel, text) {
  const f = FileManager.local(), p = abs(rel), dir = p.slice(0, p.lastIndexOf("/"));
  if (!f.fileExists(dir)) f.createDirectory(dir, true);
  f.writeString(p, text);
}
const listNotes = dir => FileManager.local().listContents(abs(dir))
  .filter(n => n.endsWith(".md")).map(n => n.slice(0, -3)).sort((a, b) => a.localeCompare(b, "de"));
// Modulnotizen liegen in Studium/SemesterXX/<Kürzel>/, darum auch Unterordner durchsuchen.
function findNotes(dir) {
  const f = FileManager.local();
  return f.listContents(abs(dir)).flatMap(n => {
    const rel = `${dir}/${n}`;
    if (n.endsWith(".md")) return [{ name: n.slice(0, -3), path: rel }];
    return f.isDirectory(abs(rel)) ? findNotes(rel) : [];
  });
}

function ensureToday() {
  const path = dailyPath(dateStr());
  if (!exists(path)) write(path, read("_Templates/Daily – Tagesnotiz.md"));
  return { path, text: read(path) };
}

// ---------- Oberfläche ----------
async function pick(title, options, message) {
  const a = new Alert();
  a.title = title;
  if (message) a.message = message;
  options.forEach(o => a.addAction(o));
  a.addCancelAction("Abbrechen");
  const i = await a.presentSheet();
  if (i < 0) throw new Cancel();
  return i;
}

async function ask(title, fields, message) {
  const a = new Alert();
  a.title = title;
  if (message) a.message = message;
  fields.forEach(f => {
    const t = a.addTextField(f.label, f.value != null ? String(f.value) : "");
    if (f.number) t.setDecimalPadKeyboard();
  });
  a.addAction("OK");
  a.addCancelAction("Abbrechen");
  if (await a.presentAlert() < 0) throw new Cancel();
  return fields.map((f, i) => f.number ? num(a.textFieldValue(i)) : a.textFieldValue(i).trim());
}

async function notify(title, body, script, params) {
  const n = new Notification();
  n.title = title;
  n.body = body;
  if (script) {
    const q = params ? "?" + Object.entries(params).map(([k, v]) => `${k}=${encodeURIComponent(v)}`).join("&") : "";
    n.openURL = `scriptable:///run/${encodeURIComponent(script)}${q}`;
  }
  await n.schedule();
}

async function askMacros(defaults = {}) {
  const v = await ask("Werte pro 100 g", MACROS.map(k => ({ label: k, value: defaults[k] ?? "", number: true })));
  return Object.fromEntries(MACROS.map((k, i) => [k, Number(fmt(v[i]))]));
}

// Scriptable hat keinen Barcode-Scanner: Kurzbefehl per x-callback starten, sein Ergebnis kommt als Text zurück.
async function runShortcut(name) {
  const cb = new CallbackURL("shortcuts://x-callback-url/run-shortcut");
  cb.addParameter("name", name);
  let r;
  try { r = await cb.open(); } catch (e) { throw new Cancel(); }
  return (r && r.result) || "";
}

// ---------- Funktionen ----------
async function mahlzeit() {
  const day = ensureToday();
  const src = SOURCES[await pick("Woher?", SOURCES)].split(" ")[0];
  const mode = await pick("Was?", ["📖 Rezept", "🥕 Zutaten", "✏️ Schätzen"]);
  let what, kcal = 0, protein = 0;

  if (mode === 0) {
    const rs = listNotes("Ernährung/Rezepte").map(n => ({ n, t: read(`Ernährung/Rezepte/${n}.md`) }))
      .sort((a, b) => (getProp(b.t, "status") === "aktiv") - (getProp(a.t, "status") === "aktiv"));
    const r = rs[await pick("Welches Rezept?", rs.map(r => (getProp(r.t, "status") === "aktiv" ? "⭐ " : "") + r.n))];
    const [p] = await ask("Portionen", [{ label: "Portionen", value: 1, number: true }]);
    kcal = num(getProp(r.t, "kcal")) * p;
    protein = num(getProp(r.t, "protein")) * p;
    what = `[[${r.n}]]` + (p !== 1 ? ` ×${fmt(p)}` : "");
  } else if (mode === 1) {
    const parts = [];
    for (;;) {
      const names = listNotes("Ernährung/Zutaten");
      const labels = names.map(n => { const pg = portionG(read(`Ernährung/Zutaten/${n}.md`)); return pg ? `${n} · ${fmt(pg)} g/Portion` : n; });
      const i = await pick(parts.length ? `Bisher: ${parts.length} Zutat(en)` : "Welche Zutat?", ["✅ Fertig", "➕ Neue Zutat anlegen", ...labels]);
      if (i === 0) break;
      let name = names[i - 2];
      if (i === 1) {
        try { name = await zutat(); } catch (e) { if (e instanceof Cancel) continue; throw e; }
      }
      const t = read(`Ernährung/Zutaten/${name}.md`), pg = portionG(t);
      const info = [`${getProp(t, "kcal")} kcal · ${getProp(t, "protein")} g Protein pro 100 g`, packInfo(t)].filter(Boolean).join("\n");
      let g;
      if (pg) {
        const [por, gr] = await ask(name, [{ label: "Portionen", value: 1, number: true }, { label: "oder Gramm", number: true }], info);
        g = gr > 0 ? gr : por * pg;
      } else {
        [g] = await ask(name, [{ label: "Gramm", number: true }], info);
      }
      kcal += num(getProp(t, "kcal")) * g / 100;
      protein += num(getProp(t, "protein")) * g / 100;
      parts.push(`[[${name}]] ${fmt(g)} g`);
    }
    if (!parts.length) throw new Cancel();
    what = parts.join(" + ");
  } else {
    const [n, k, p] = await ask("Schätzen", [{ label: "Was?" }, { label: "kcal", number: true }, { label: "Protein (g)", number: true }]);
    what = n || "Essen";
    kcal = k;
    protein = p;
  }

  kcal = Math.round(kcal);
  protein = Math.round(protein);
  const tk = Math.round(num(getProp(day.text, "kcal"))) + kcal;
  const tp = Math.round(num(getProp(day.text, "protein"))) + protein;
  let text = setProp(setProp(day.text, "kcal", tk), "protein", tp);
  text = insertMeal(text, `- ${src} ${what} ~${kcal} / ${protein}`);
  write(day.path, text);
  await notify(`+${kcal} kcal ${medal(tk, tp)}`.trim(), `Heute ${tk} kcal · ${tp} g Protein`);
}

const packFields = (packung, portionen) => [
  { label: "Packung (g), z. B. 225", value: packG(packung) || "" },
  { label: "Portionen/Stück pro Packung", value: portionen || "" },
];
function packMeta(pack, por) {
  const m = {}, g = packG(pack), n = num(por);
  if (g > 0) m.packung = `${fmt(g)} g`;
  if (n > 0) m.portionen = fmt(n);
  return m;
}
async function askPack(title, packung, portionen) {
  const [pack, por] = await ask(title, packFields(packung, portionen), "Packung & Portionen (leer lassen = überspringen)");
  return packMeta(pack, por);
}

async function scanBarcode() {
  for (;;) {
    const c = String(await runShortcut("LG Barcode")).trim();
    if (isBarcode(c)) return c;
    const i = await pick("Kein Strichcode", ["📷 Nochmal scannen", "🔢 Nummer eintippen"], "Das war vermutlich ein QR-Code. Bitte den Strichcode (Zahlen unter den Strichen) scannen.");
    if (i === 1) return await typeBarcode();
  }
}

async function typeBarcode() {
  for (;;) {
    const t = (await ask("Barcode", [{ label: "Nummer" }], "8 bis 14 Ziffern"))[0];
    if (isBarcode(t)) return t.trim();
  }
}

// input: Barcode-Text oder Wörterbuch {kcal, protein, kh, fett, ballaststoffe} aus Kurzbefehle. Gibt den Zutatennamen zurück.
async function zutat(input) {
  let vals = {}, meta = {}, code = null, name = "";
  if (isBarcode(input)) code = String(input).trim();
  else if (input && typeof input === "object") for (const k of MACROS) if (input[k] != null) vals[k] = Number(fmt(num(input[k])));

  if (!code && !Object.keys(vals).length) {
    const m = await pick("Neue Zutat", ["📷 Barcode scannen", "🧾 Nährwerttabelle fotografieren", "🔢 Barcode eintippen", "✏️ Werte eintippen"]);
    if (m === 0) code = await scanBarcode();
    else if (m === 1) vals = await askMacros(parseJsonVals(await runShortcut("LG Nährwerte")) || {});
    else if (m === 2) code = await typeBarcode();
    else vals = await askMacros();
  }
  if (code) {
    let r = null;
    try {
      const fields = "product_name,brands,quantity,serving_quantity,nutriments,ingredients_analysis_tags,labels_tags,nova_group,nutriscore_grade,image_front_small_url";
      const req = new Request(`https://world.openfoodfacts.org/api/v2/product/${code}.json?fields=${fields}`);
      req.headers = { "User-Agent": "LifeGameScriptable/1.0" };
      r = parseOff(await req.loadJSON());
    } catch (e) { /* offline: unten manuell */ }
    if (r) ({ name, vals, meta } = r);
    else vals = await askMacros();
  }
  const warn = meta.ernaehrung === "nicht vegetarisch" ? "⚠️ Nicht vegetarisch!\n" : "";

  const names = listNotes("Ernährung/Zutaten");
  let target = code ? names.find(n => getProp(read(`Ernährung/Zutaten/${n}.md`), "barcode") === code) : null;
  if (!target) {
    const label = [name, meta.marke].filter(Boolean).join(" · ");
    const i = await pick("Welche Zutat ist das?", ["➕ Neue Zutat", ...names], (warn + label) || undefined);
    target = i === 0 ? null : names[i - 1];
  }

  if (target) {
    const path = `Ernährung/Zutaten/${target}.md`, t = read(path);
    if (!num(getProp(t, "portionen"))) {
      try { Object.assign(meta, await askPack(target, meta.packung || getProp(t, "packung"), meta.portionen)); } catch (e) { if (!(e instanceof Cancel)) throw e; }
    }
    const d = diff(t, vals, meta);
    const changed = d.length || (code && getProp(t, "barcode") !== code) || (meta.bild && getProp(t, "bild") !== meta.bild);
    if (!changed) { await notify("Keine Unterschiede", target); return target; }
    if (await pick(target, ["Aktualisieren", "Behalten"], warn + (d.length ? d.join("\n") : "Werte gleich. Barcode/Bild speichern?")) === 0)
      write(path, applyInfo(t, vals, meta, code));
    return target;
  }

  const [rawName, pack, por] = await ask("Name der Zutat", [{ label: "Name", value: name }, ...packFields(meta.packung, meta.portionen)], warn || undefined);
  const n = cleanName(rawName);
  if (!n) throw new Cancel();
  Object.assign(meta, packMeta(pack, por));
  const path = `Ernährung/Zutaten/${n}.md`;
  if (exists(path)) { await notify("Existiert schon", n); return n; }
  const full = Object.fromEntries(MACROS.map(k => [k, vals[k] ?? 0]));
  write(path, applyInfo(read("_Templates/Ernährung – Zutat.md"), full, meta, code));
  await notify(warn ? "⚠️ Zutat angelegt, nicht vegetarisch" : "✅ Zutat angelegt", n);
  return n;
}

// kind: "prep" | "einkauf" | "kcal". Im Hintergrund (Automation) nur Mitteilung, in der App direkt fragen.
async function check(kind) {
  const day = ensureToday();
  if (kind === "kcal") {
    const k = Math.round(num(getProp(day.text, "kcal")));
    const p = Math.round(num(getProp(day.text, "protein")));
    if (k < GOAL_KCAL) await notify(`Noch ${GOAL_KCAL - k} kcal bis 🥇`, `Heute ${k} kcal · ${p} g Protein ${medal(k, p)}`.trim(), "LG Mahlzeit");
    return;
  }
  if (getProp(day.text, kind) === "true") return;
  const q = kind === "prep" ? "Overnight Oats für morgen vorbereitet?" : "Wocheneinkauf erledigt?";
  if (!config.runsInApp) { await notify(q, "Tippen zum Abhaken", "LG Check", { kind }); return; }
  if (await pick(q, ["✅ Ja", "Noch nicht"]) === 0) write(day.path, setProp(day.text, kind, "true"));
}

function widget() {
  const days = [];
  for (let i = 0; i < 60; i++) { const p = dailyPath(dateStr(-i)); days.push(exists(p) ? read(p) : null); }
  const t = days[0] || "";
  const k = Math.round(num(getProp(t, "kcal"))), p = Math.round(num(getProp(t, "protein")));
  const w = new ListWidget();
  w.url = "scriptable:///run/LG%20Mahlzeit";
  const line = (s, size = 13, bold = false) => { const x = w.addText(s); x.font = bold ? Font.boldSystemFont(size) : Font.systemFont(size); };
  line(`🍽️ ${k} / ${GOAL_KCAL} ${medal(k, p)}`, 15, true);
  line(`💪 ${p} / ${GOAL_PROTEIN} g`);
  line(`🔥 Essen ${streak(days, essenOk)} · 📚 ${streak(days, lernenOk)}`);
  line(`🌙 Prep ${getProp(t, "prep") === "true" ? "✅" : "❌"}`);
  const active = runNotes().find(r => getProp(r.t, "status") === "läuft");
  if (active) {
    const mod = (getProp(active.t, "modifier") || "").replace(/^\d+\. /, "");
    line(`▶️ ${mod.slice(0, 22)} · ${minutesBetween(getProp(active.t, "start"), hhmm(new Date()))} min`, 12, true);
    w.url = "scriptable:///run/LG%20Run%20beenden";
  }
  return w;
}

// ---------- Runs: LG Würfeln / LG Run beenden ----------
const runNotes = () => exists("LifeGame/Runs")
  ? listNotes("LifeGame/Runs").map(n => ({ n, t: read(`LifeGame/Runs/${n}.md`) })) : [];

function uniqueName(dir, base) {
  let n = base, i = 2;
  while (exists(`${dir}/${n}.md`)) n = `${base} ${i++}`;
  return n;
}

// Plausibilitäts-Check: 3 h nach Start fragen, ob der Run noch läuft. „Weiter“ fragt 1 h später wieder.
const checkId = name => `lg-run-check:${name}`;

async function scheduleCheck(name, inMinutes, elapsedAtFire) {
  const base = "scriptable:///run/LG%20Run%20beenden?run=" + encodeURIComponent(name);
  const n = new Notification();
  n.identifier = checkId(name);
  n.title = "⏱️ Run läuft noch?";
  n.body = `${name} läuft seit ca. ${Math.round(elapsedAtFire / 60)} h. Weiter oder beenden?`;
  n.openURL = base;
  n.addAction("▶️ Weiter (1 h)", base + "&weiter=1");
  n.addAction("🏁 Beenden", base);
  n.setTriggerDate(new Date(Date.now() + inMinutes * 60000));
  await n.schedule();
}

async function wuerfeln() {
  const area = ["Ernährung", "Studium"][await pick("Welcher Bereich?", ["🍳 Ernährung", "📚 Studium"])];
  const areaPath = `LifeGame/Bereiche/${area}.md`;
  let areaText = read(areaPath);
  const dice = parseDice(areaText), today = dateStr(), week = isoWeek(today);

  let mutator = getProp(areaText, "mutator_woche") === week ? getProp(areaText, "mutator") : "";
  if (!mutator && dice.mutators.length && await pick(`Wochen-Mutator ${week}`, ["🎲 Jetzt würfeln", "Später"]) === 0) {
    mutator = dice.mutators[Math.floor(Math.random() * dice.mutators.length)].text;
    areaText = setProp(setProp(areaText, "mutator", JSON.stringify(mutator)), "mutator_woche", week);
    write(areaPath, areaText);
  }

  let bezug = "", short = "", info = mutator ? `Wochen-Mutator: ${mutator}` : "";
  if (area === "Studium") {
    const mods = findNotes("Studium").map(n => ({ name: n.name, t: read(n.path) }))
      .filter(m => getProp(m.t, "kuerzel") && getProp(m.t, "status") === "offen")
      .map(m => ({ name: m.name, kuerzel: getProp(m.t, "kuerzel"), pruefung: getProp(m.t, "pruefung") }));
    const w = subjectWeights(mods, today), total = w.reduce((a, x) => a + x.w, 0);
    const i = await pick("Welches Fach?", [`🎲 Würfeln (${w.map(x => `${x.kuerzel} ${x.w}/${total}`).join(" · ")})`, ...w.map(x => x.kuerzel)], info || undefined);
    const f = i === 0 ? weightedPick(w, Math.random) : w[i - 1];
    bezug = `[[${f.name}]]`;
    short = f.kuerzel;
    if (i === 0) info = `🎲 Fach: ${f.kuerzel}` + (info ? `\n${info}` : "");
  }

  const free = rerollsUsed(runNotes().map(r => r.t), area, week) === 0;
  let rerolled = false, chosen;
  for (;;) {
    const d = draft(dice.d20, 3, Math.random);
    const opts = d.map(e => `${rarity(e.n)} ${e.n}. ${e.text}`);
    if (free && !rerolled) opts.push("🔄 Reroll (1× gratis diese Woche)");
    const i = await pick("Draft: 1 aussuchen", opts, info || undefined);
    if (i === 3) { rerolled = true; continue; }
    chosen = d[i];
    break;
  }

  if (area === "Ernährung" && /Zufälliges Rezept/i.test(chosen.text)) {
    const rs = listNotes("Ernährung/Rezepte");
    const r = rs[Math.floor(Math.random() * rs.length)];
    bezug = `[[${r}]]`;
    short = r;
  }

  const name = uniqueName("LifeGame/Runs", cleanName(`${today} ${area}${short ? " " + short : ""}`));
  let t = read("_Templates/LifeGame – Run.md").replace(/\{\{date:YYYY-MM-DD\}\}/g, today);
  t = setProp(t, "bereich", JSON.stringify(`[[${area}]]`));
  if (bezug) t = setProp(t, "bezug", JSON.stringify(bezug));
  t = setProp(t, "modifier", JSON.stringify(`${chosen.n}. ${chosen.text}`));
  t = setProp(t, "start", JSON.stringify(hhmm(new Date())));
  t = setProp(t, "status", "läuft");
  if (rerolled) t = setProp(t, "reroll", "true");
  write(`LifeGame/Runs/${name}.md`, t);
  await scheduleCheck(name, 180, 180);
  await notify(`▶️ Run gestartet: ${rarity(chosen.n)} ${chosen.text}`, [short, mutator && `Mutator: ${mutator}`].filter(Boolean).join(" · ") || area, "LG Run beenden");
}

async function beenden() {
  const q = (typeof args !== "undefined" && args.queryParameters) || {};
  const open = runNotes().filter(r => getProp(r.t, "status") === "läuft").sort((a, b) => a.n < b.n ? 1 : -1);
  if (!open.length) { await notify("Kein laufender Run", "Mit LG Würfeln einen starten."); return; }
  const byName = q.run ? open.find(o => o.n === q.run) : null;
  if (q.run && !byName) return; // schon beendet
  const end = hhmm(new Date());
  if (byName && q.weiter) { await scheduleCheck(byName.n, 60, minutesBetween(getProp(byName.t, "start"), end) + 60); return; }
  const r = byName || (open.length === 1 ? open[0] : open[await pick("Welcher Run?", open.map(o => o.n))]);
  const suggested = minutesBetween(getProp(r.t, "start"), end);
  const warn = suggested > 180 ? "\n⚠️ Lief über 3 h, Dauer prüfen." : "";
  const b = await pick("Bewertung", RATINGS, `${r.n}\n${getProp(r.t, "modifier") || ""}${warn}`) + 1;
  const [seed, dur] = await ask("Run beenden", [{ label: "Ursache / Seed (optional)" }, { label: "Dauer (min)", value: suggested, number: true }]);
  const area = (getProp(r.t, "bereich") || "").replace(/\[|\]/g, "");
  const minutes = Math.round(dur);

  let t = setProp(setProp(setProp(setProp(r.t, "bewertung", b), "status", "fertig"), "ende", JSON.stringify(end)), "dauer_min", minutes);
  if (seed) t = t.replace(/^\*\*Ursache \/ Seed:\*\*.*$/m, () => `**Ursache / Seed:** ${seed}`);

  const entries = exists("LifeGame/Codex") ? listNotes("LifeGame/Codex").map(n => ({ n, t: read(`LifeGame/Codex/${n}.md`) }))
    .filter(e => !getProp(e.t, "bereich") || getProp(e.t, "bereich").includes(area)) : [];
  const ci = await pick("Codex: hat der Run etwas getestet?", ["Nein", "➕ Neue Vermutung", ...entries.map(e => e.n)]);
  let link = ci > 1 ? entries[ci - 2].n : null;
  if (ci === 1) {
    const [sentence] = await ask("Neue Vermutung", [{ label: "Kombination → Wirkung" }]);
    const cn = cleanName(sentence).slice(0, 80);
    if (cn) {
      link = uniqueName("LifeGame/Codex", cn);
      let ct = read("_Templates/LifeGame – Codex-Eintrag.md").replace(/\{\{date:YYYY-MM-DD\}\}/g, dateStr());
      ct = setProp(ct, "bereich", JSON.stringify(`[[${area}]]`)).replace(/^> Kombination → Wirkung$/m, () => `> ${sentence}`);
      write(`LifeGame/Codex/${link}.md`, ct);
    }
  }
  if (link) t = setProp(t, "codex", JSON.stringify([...getList(t, "codex"), `[[${link}]]`]));
  write(`LifeGame/Runs/${r.n}.md`, t);
  Notification.removePending([checkId(r.n)]);

  let body = `${minutes} min`;
  if (area === "Studium" && minutes > 0) {
    const date = /^\d{4}-\d{2}-\d{2}/.test(getProp(t, "datum") || "") ? getProp(t, "datum") : dateStr();
    const path = dailyPath(date);
    if (!exists(path)) write(path, read("_Templates/Daily – Tagesnotiz.md"));
    const dt = read(path), total = Math.round(num(getProp(dt, "studium_min"))) + minutes;
    write(path, setProp(dt, "studium_min", total));
    body = `+${minutes} min Lernen · heute ${total} min ${total >= 25 ? "🔥" : ""}`.trim();
  }
  await notify(`${RATINGS[b - 1]}-Run beendet`, body + (link ? ` · Codex: ${link}` : ""));
}

// Interaktive Skripte als Homescreen-Widget: statt Dialogen (gehen im Widget nicht) ein Button, der das Skript in der App startet.
const BUTTONS = { "LG Würfeln": ["🎲", "Run würfeln"], "LG Run beenden": ["🏁", "Run beenden"], "LG Mahlzeit": ["🍽️", "Mahlzeit loggen"], "LG Zutat": ["🥕", "Zutat scannen"], "LG Check": ["✅", "kcal-Check"] };

function buttonWidget(name) {
  const [icon, label] = BUTTONS[name] || ["▶️", name];
  const w = new ListWidget();
  w.url = `scriptable:///run/${encodeURIComponent(name)}`;
  w.addSpacer();
  w.addText(icon).font = Font.systemFont(36);
  w.addSpacer(4);
  w.addText(label).font = Font.boldSystemFont(15);
  w.addSpacer();
  return w;
}

async function run(fn) {
  if (config.runsInWidget) { Script.setWidget(buttonWidget(Script.name())); Script.complete(); return; }
  try { await fn(); }
  catch (e) {
    if (!(e instanceof Cancel)) {
      const a = new Alert();
      a.title = "LifeGame Fehler";
      a.message = String(e.message || e);
      a.addAction("OK");
      await a.presentAlert();
    }
  }
  Script.complete();
}

module.exports = { findNotes, wuerfeln, beenden, getList, parseDice, rarity, draft, subjectWeights, weightedPick, isoWeek, rerollsUsed, minutesBetween, dailyPath, run, mahlzeit, zutat, check, widget, parseJsonVals, isBarcode, applyInfo, setImage, getProp, setProp, insertMeal, medal, streak, essenOk, lernenOk, diff, parseOff, dateStr, cleanName, packG, portionG, packInfo, packMeta };
