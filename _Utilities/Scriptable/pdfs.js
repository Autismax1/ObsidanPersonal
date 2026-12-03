// Uni-PDFs aus Proton Drive in den Vault holen: iPhone/iPad-Gegenstück zu _Utilities/pull-pdfs.sh.
// Das Einstiegs-Skript "PDFs holen" lädt diese Datei per importModule aus dem Vault (kommt per FIT).
// Anleitung: _Utilities/Kurzbefehle/02 PDFs holen.md
//
// Quelle: Lesezeichen "Proton" = Ordner "Studium" in Proton Drive
//   Semester/SemesterXX/<Modul>/{Vorlesung,GoodNotes,Praktikum}/**.pdf
// Ziel:   Lesezeichen "Vault"
//   Studium/Semester/SemesterXX/<Modul>/attachments/{Vorlesung,GoodNotes,Praktikum}/**.pdf
// Kopiert nur, löscht nie etwas im Vault (wie rclone copy).

const VAULT = "Vault", PROTON = "Proton";
const SUBS = ["Vorlesung", "GoodNotes", "Praktikum"];

class Cancel extends Error {}

// ---------- reine Helfer (ohne Scriptable, in Node testbar) ----------
const isPdf = name => /\.pdf$/i.test(name) && !name.startsWith(".");
const isSemester = name => /^Semester\d+$/.test(name);

// Pfad im Vault (relativ zum Vault-Ordner) für eine PDF aus Proton.
function targetRel(sem, mod, sub, rel) {
  return `Studium/Semester/${sem}/${mod}/attachments/${sub}/${rel}`;
}

// "neu", "aktualisieren" oder null (schon aktuell). src/dst: {size, mtime} oder null.
function action(src, dst) {
  if (!dst) return "neu";
  if (src.size !== dst.size || src.mtime > dst.mtime) return "aktualisieren";
  return null;
}

// ---------- Dateien (Scriptable) ----------
function bookmark(name) {
  const f = FileManager.local();
  if (!f.bookmarkExists(name)) throw new Error(`Kein Datei-Lesezeichen "${name}". Scriptable → Einstellungen → Datei-Lesezeichen anlegen (Anleitung: 02 PDFs holen).`);
  return f.bookmarkedPath(name);
}

const fm = () => FileManager.local();
const join = (...p) => p.reduce((a, b) => fm().joinPath(a, b));

// Cloud-Dateien (Proton Drive) sind oft nur Platzhalter: vor dem Lesen laden.
async function ensureLocal(path) {
  try { if (!fm().isFileDownloaded(path)) await fm().downloadFileFromiCloud(path); } catch (e) {}
}

const dirs = path => fm().listContents(path).filter(n => !n.startsWith(".") && fm().isDirectory(join(path, n))).sort();

// Alle PDFs unter path, als relative Pfade.
function pdfsIn(path, prefix = "") {
  if (!fm().fileExists(path) || !fm().isDirectory(path)) return [];
  let out = [];
  for (const n of fm().listContents(path).sort()) {
    if (n.startsWith(".")) continue;
    const p = join(path, n), rel = prefix ? `${prefix}/${n}` : n;
    if (fm().isDirectory(p)) out = out.concat(pdfsIn(p, rel));
    else if (isPdf(n)) out.push(rel);
  }
  return out;
}

const stat = path => fm().fileExists(path)
  ? { size: fm().fileSize(path), mtime: (fm().modificationDate(path) || new Date(0)).getTime() }
  : null;

function mkdirFor(path) {
  const dir = path.slice(0, path.lastIndexOf("/"));
  if (!fm().fileExists(dir)) fm().createDirectory(dir, true);
}

async function pickSemesters(all) {
  const a = new Alert();
  a.title = "PDFs holen";
  a.message = "Welche Semester?";
  a.addAction("Alle");
  for (const s of all) a.addAction(s);
  a.addCancelAction("Abbrechen");
  const i = await a.presentSheet();
  if (i < 0) throw new Cancel();
  return i === 0 ? all : [all[i - 1]];
}

async function holen() {
  const src = bookmark(PROTON), vault = bookmark(VAULT);
  const semRoot = join(src, "Semester");
  if (!fm().fileExists(semRoot)) throw new Error(`Im Lesezeichen "Proton" fehlt der Ordner "Semester". Das Lesezeichen muss auf den Ordner "Studium" in Proton Drive zeigen.`);
  const sems = dirs(semRoot).filter(isSemester);
  if (!sems.length) throw new Error("Keine Semester-Ordner in Proton Drive gefunden.");

  const count = { neu: 0, aktualisieren: 0, aktuell: 0 }, errors = [];
  for (const sem of await pickSemesters(sems)) {
    for (const mod of dirs(join(semRoot, sem))) {
      for (const sub of SUBS) {
        const base = join(semRoot, sem, mod, sub);
        for (const rel of pdfsIn(base)) {
          const from = join(base, rel), to = join(vault, targetRel(sem, mod, sub, rel));
          try {
            await ensureLocal(from);
            const act = action(stat(from), stat(to));
            if (!act) { count.aktuell++; continue; }
            mkdirFor(to);
            if (act === "aktualisieren") fm().remove(to);
            fm().copy(from, to);
            count[act]++;
          } catch (e) {
            errors.push(`${sem}/${mod}/${sub}/${rel}: ${e.message || e}`);
          }
        }
      }
    }
  }

  const a = new Alert();
  a.title = errors.length ? "PDFs holen: mit Fehlern" : "PDFs holen: fertig";
  a.message = `${count.neu} neu · ${count.aktualisieren} aktualisiert · ${count.aktuell} schon aktuell`
    + (errors.length ? `\n\n${errors.length} Fehler:\n` + errors.slice(0, 5).join("\n") + (errors.length > 5 ? "\n…" : "") : "");
  a.addAction("OK");
  await a.presentAlert();
}

async function run(fn) {
  try { await fn(); }
  catch (e) {
    if (!(e instanceof Cancel)) {
      const a = new Alert();
      a.title = "PDFs holen: Fehler";
      a.message = String(e.message || e);
      a.addAction("OK");
      await a.presentAlert();
    }
  }
  Script.complete();
}

module.exports = { run, holen, isPdf, isSemester, targetRel, action };
