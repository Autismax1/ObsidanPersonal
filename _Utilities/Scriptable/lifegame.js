// LifeGame für Scriptable. Die Einstiegs-Skripte laden diese Datei per importModule aus dem Vault,
// so kommen Updates einfach per FIT-Sync aufs Gerät. Anleitung: _Utilities/Kurzbefehle/00 Einrichtung.md

const BOOKMARK = "Vault";
const SOURCES = ["🍳 selbst", "📦 Mealprep", "🍽️ auswärts", "🛵 Lieferung", "🎉 eingeladen", "🍫 Snack"];
const MACROS = ["kcal", "protein", "kh", "fett", "ballaststoffe"];
const META = ["marke", "packung", "ernaehrung", "nova", "nutriscore", "bild"];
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
  const re = new RegExp("^" + esc(key) + ":.*$", "m");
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

const isBarcode = s => /^\d{8,14}$/.test(String(s ?? "").trim());

function setImage(text, url) {
  const line = `![Produkt|120](${url})`, re = /^!\[Produkt\|120\]\(.*\)$/m;
  if (re.test(text)) return text.replace(re, () => line);
  const i = text.indexOf("\n## Notizen");
  return i < 0 ? text.replace(/\n*$/, "\n\n" + line + "\n") : text.slice(0, i) + "\n" + line + "\n" + text.slice(i);
}

function applyInfo(text, vals, meta = {}, code) {
  for (const k of Object.keys(vals)) text = setProp(text, k, fmt(vals[k]));
  for (const [k, v] of Object.entries(meta)) text = setProp(text, k, k === "nova" ? v : JSON.stringify(v));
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
    ernaehrung: diet([...(p.ingredients_analysis_tags || []), ...(p.labels_tags || [])]),
    nova: p.nova_group ? String(p.nova_group) : "",
    nutriscore: /^[a-e]$/.test(p.nutriscore_grade || "") ? p.nutriscore_grade.toUpperCase() : "",
    bild: p.image_front_small_url || "",
  };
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
      const i = await pick(parts.length ? `Bisher: ${parts.length} Zutat(en)` : "Welche Zutat?", ["✅ Fertig", "➕ Neue Zutat anlegen", ...names]);
      if (i === 0) break;
      let name = names[i - 2];
      if (i === 1) {
        try { name = await zutat(); } catch (e) { if (e instanceof Cancel) continue; throw e; }
      }
      const t = read(`Ernährung/Zutaten/${name}.md`);
      const [g] = await ask(name, [{ label: "Gramm", number: true }], `${getProp(t, "kcal")} kcal · ${getProp(t, "protein")} g Protein pro 100 g`);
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

// input: Barcode-Text oder Wörterbuch {kcal, protein, kh, fett, ballaststoffe} aus Kurzbefehle. Gibt den Zutatennamen zurück.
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
      const fields = "product_name,brands,quantity,nutriments,ingredients_analysis_tags,labels_tags,nova_group,nutriscore_grade,image_front_small_url";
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
    const path = `Ernährung/Zutaten/${target}.md`, t = read(path), d = diff(t, vals, meta);
    const changed = d.length || (code && getProp(t, "barcode") !== code) || (meta.bild && getProp(t, "bild") !== meta.bild);
    if (!changed) { await notify("Keine Unterschiede", target); return target; }
    if (await pick(target, ["Aktualisieren", "Behalten"], warn + (d.length ? d.join("\n") : "Werte gleich. Barcode/Bild speichern?")) === 0)
      write(path, applyInfo(t, vals, meta, code));
    return target;
  }

  const n = cleanName((await ask("Name der Zutat", [{ label: "Name", value: name }], warn || undefined))[0]);
  if (!n) throw new Cancel();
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
  return w;
}

// Interaktive Skripte als Homescreen-Widget: statt Dialogen (gehen im Widget nicht) ein Button, der das Skript in der App startet.
const BUTTONS = { "LG Mahlzeit": ["🍽️", "Mahlzeit loggen"], "LG Zutat": ["🥕", "Zutat scannen"], "LG Check": ["✅", "kcal-Check"] };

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

module.exports = { dailyPath, run, mahlzeit, zutat, check, widget, parseJsonVals, isBarcode, applyInfo, setImage, getProp, setProp, insertMeal, medal, streak, essenOk, lernenOk, diff, parseOff, dateStr, cleanName };
