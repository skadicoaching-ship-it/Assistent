"""Serie „12 Zeichen vor den Raunächten“ (11.–22.12.) + Kartentisch-Videos + Drehplan.

Erzeugt plan.json (Titelbilder + Captions für die Handy-Seite) und DREHPLAN.md.
"""
import json
from datetime import date
from pathlib import Path

WT = ["Mo", "Di", "Mi", "Do", "Fr", "Sa", "So"]
SIG = "Ich bin Skadi – die Karten zeigen dir Wege. Gehen tust du sie selbst."

# (Datum, Zeichen, Symbol, Element, Raunacht-Nr, Thema, Nacht-Datum, Monat, Hook, Skript, Loslassen-Stichwort, Extra-CTA)
Z = [
 ("2026-12-11", "Schütze", "♐", "Feuer", 3, "Wünsche & Visionen", "26./27.12.", "März",
  "Schütze, das nimmst du NICHT mit ins neue Jahr",
  ["Schütze, du bist gerade in deiner Saison – und trotzdem fühlt sich vieles nach Abschied an.",
   "Du hast dieses Jahr viel ausprobiert, bist losgelaufen, hast Türen aufgemacht. Nicht alle haben sich gelohnt.",
   "In den Raunächten darfst du loslassen: die Pläne, die du nur angefangen hast, um niemanden zu enttäuschen.",
   "Deine Nacht ist die dritte Raunacht – Wünsche & Visionen, vom 26. auf den 27. Dezember. Da darfst du wieder groß träumen."],
  "halbe Pläne", "Morgen ist Widder dran – folg mir, damit du dein Zeichen nicht verpasst."),
 ("2026-12-12", "Widder", "♈", "Feuer", 4, "Kraft & Mut", "27./28.12.", "April",
  "Widder, du musst nicht immer kämpfen",
  ["Widder, du warst dieses Jahr oft die, die vorangeht. Die, die nicht aufgibt.",
   "Aber ganz ehrlich: Wie oft hast du gekämpft, obwohl du eigentlich Ruhe gebraucht hättest?",
   "Lass in den Raunächten die Erschöpfung los, die du ignorierst – und das Gefühl, alles allein stemmen zu müssen.",
   "Deine Nacht ist die vierte – Kraft & Mut, vom 27. auf den 28. Dezember. Deine Kraft ist da. Sie muss nicht ständig beweisen, dass es sie gibt."],
  "Dauer-Kampfmodus", "Morgen: Löwe. Welches Zeichen bist du? Schreib's mir in die Kommentare."),
 ("2026-12-13", "Löwe", "♌", "Feuer", 5, "Liebe & Lebensfreude", "28./29.12.", "Mai",
  "Löwe, wann hast du zuletzt für DICH gestrahlt?",
  ["Löwe, du bist das Licht für viele. Du hörst zu, du feuerst an, du hältst zusammen.",
   "Und manchmal vergisst du dabei, dass du auch gesehen werden willst.",
   "Lass in den Raunächten los, was dich klein gemacht hat – und Menschen, für die du immer nur Bühne warst.",
   "Deine Nacht ist die fünfte – Liebe & Lebensfreude, vom 28. auf den 29. Dezember. Da geht's um dich und das, was dich wieder leuchten lässt."],
  "Bühne für andere sein", "Morgen geht's mit den Erdzeichen weiter: Stier. Und heute Abend um 20 Uhr bin ich live."),
 ("2026-12-14", "Stier", "♉", "Erde", 6, "Fülle & Dankbarkeit", "29./30.12.", "Juni",
  "Stier, du hältst an etwas fest, das dir nicht guttut",
  ["Stier, du bist treu. Zu Menschen, zu Gewohnheiten, zu Orten.",
   "Das ist deine Stärke – bis du an etwas festhältst, nur weil es vertraut ist.",
   "In den Raunächten darfst du loslassen, was sich sicher anfühlt, dich aber nicht mehr nährt.",
   "Deine Nacht ist die sechste – Fülle & Dankbarkeit, vom 29. auf den 30. Dezember. Schau hin, was dich wirklich reich macht."],
  "Festhalten aus Gewohnheit", "Morgen: Jungfrau. Und nur noch bis morgen gilt der Frühbucherpreis für meine Raunacht-Begleitung – Link in der Bio."),
 ("2026-12-15", "Jungfrau", "♍", "Erde", 9, "Ernte & Selbstwert", "1./2.1.", "September",
  "Jungfrau, du musst nicht perfekt sein",
  ["Jungfrau, du hast dieses Jahr so viel geschafft. Und trotzdem siehst du vor allem, was noch fehlt.",
   "Du räumst auf, du planst, du kümmerst dich – um alle.",
   "Lass in den Raunächten den Anspruch los, perfekt sein zu müssen, um etwas wert zu sein.",
   "Deine Nacht ist die neunte – Ernte & Selbstwert, vom 1. auf den 2. Januar. Da erntest du und erkennst endlich an, was du geleistet hast."],
  "Perfektionismus", "Morgen: Zwillinge. Und heute ist der letzte Tag für den Frühbucherpreis – Link in der Bio."),
 ("2026-12-16", "Zwillinge", "♊", "Luft", 10, "Beziehungen & Gemeinschaft", "2./3.1.", "Oktober",
  "Zwilling, nicht jedes Gespräch verdient deine Energie",
  ["Zwilling, du bist mit allen verbunden. Du redest, du hörst zu, du vermittelst.",
   "Aber manche Gespräche haben dich dieses Jahr mehr gekostet, als sie dir gegeben haben.",
   "Lass in den Raunächten Kontakte los, nach denen du dich nur noch leer fühlst – auch wenn's sich komisch anfühlt.",
   "Deine Nacht ist die zehnte – Beziehungen & Gemeinschaft, vom 2. auf den 3. Januar. Wer soll im neuen Jahr wirklich an deiner Seite sein?"],
  "Energieräuber", "Morgen: Waage."),
 ("2026-12-17", "Waage", "♎", "Luft", 12, "Abschluss & Frieden", "4./5.1.", "Dezember",
  "Waage, du darfst auch mal NEIN sagen",
  ["Waage, du willst, dass es allen gut geht. Du gleichst aus, du vermittelst, du schluckst runter.",
   "Und irgendwo dazwischen bist du dieses Jahr selbst aus dem Gleichgewicht geraten.",
   "Lass in den Raunächten das Bedürfnis los, es allen recht zu machen.",
   "Deine Nacht ist die zwölfte – Abschluss & Frieden, vom 4. auf den 5. Januar. Frieden heißt nicht, alles zu schlucken. Frieden fängt bei dir an."],
  "Es-allen-recht-machen", "Morgen: Wassermann."),
 ("2026-12-18", "Wassermann", "♒", "Luft", 7, "Vertrauen & Hingabe", "30./31.12.", "Juli",
  "Wassermann, du musst nicht alles im Kopf lösen",
  ["Wassermann, du denkst voraus. Du hast Ideen, Visionen, Pläne für alles.",
   "Aber dieses Jahr hat dir gezeigt: Nicht alles lässt sich durchdenken.",
   "Lass in den Raunächten die Kontrolle los – und das Gefühl, immer anders sein zu müssen, um richtig zu sein.",
   "Deine Nacht ist die siebte – Vertrauen & Hingabe, vom 30. auf den 31. Dezember. Vertrau mal dem, was du fühlst."],
  "Kontrolle", "Ab morgen kommen die Wasserzeichen. Krebs, du bist dran."),
 ("2026-12-19", "Krebs", "♋", "Wasser", 1, "Wurzeln & Herkunft", "24./25.12.", "Januar",
  "Krebs, deine Raunacht ist die allererste",
  ["Krebs, du bist das Zuhause für andere. Du fühlst alles – oft mehr, als du zeigst.",
   "Dieses Jahr hast du viel getragen. Vielleicht auch Dinge aus deiner Familie, die gar nicht deine sind.",
   "Lass in den Raunächten alte Rollen los. Du musst nicht mehr die sein, die alle zusammenhält.",
   "Deine Nacht ist die erste – Wurzeln & Herkunft, die Heilige Nacht vom 24. auf den 25. Dezember. Mit dir beginnt alles."],
  "alte Familienrollen", "Morgen: Skorpion. Und morgen Abend um 20 Uhr bin ich live."),
 ("2026-12-20", "Skorpion", "♏", "Wasser", 2, "Loslassen & Vergebung", "25./26.12.", "Februar",
  "Skorpion, wem hast du noch nicht verziehen?",
  ["Skorpion, du vergisst nichts. Und ehrlich – das hat dich dieses Jahr oft geschützt.",
   "Aber manche Verletzungen trägst du so lange mit dir herum, dass sie schwerer wiegen als die Menschen, die sie dir zugefügt haben.",
   "Lass in den Raunächten den Groll los. Nicht für die anderen – für dich.",
   "Deine Nacht ist die zweite – Loslassen & Vergebung, vom 25. auf den 26. Dezember. Diese Nacht ist wie für dich gemacht."],
  "Groll", "Morgen: Fische. Und heute Abend um 20 Uhr bin ich live – komm vorbei."),
 ("2026-12-21", "Fische", "♓", "Wasser", 11, "Innenschau & Weisheit", "3./4.1.", "November",
  "Fische, deine Intuition hatte recht",
  ["Fische, du spürst Dinge, bevor andere sie sehen. Und manchmal zweifelst du genau daran.",
   "Dieses Jahr hast du dich oft angepasst, um nicht zu viel zu sein.",
   "Lass in den Raunächten die Zweifel an deiner Intuition los.",
   "Deine Nacht ist die elfte – Innenschau & Weisheit, vom 3. auf den 4. Januar. Und Fische: Schreib in den Raunächten jeden Morgen deine Träume auf."],
  "Selbstzweifel", "Morgen das Finale: Steinbock. Und heute ist Yule – die längste Nacht des Jahres."),
 ("2026-12-22", "Steinbock", "♑", "Erde", 8, "Übergang & Neubeginn", "31.12./1.1.", "August",
  "Steinbock, deine Saison beginnt – und dein Neubeginn",
  ["Steinbock, seit gestern ist Steinbock-Saison. Du bist die, die durchhält, wenn alle anderen aufgeben.",
   "Du hast dieses Jahr Verantwortung getragen – oft still und ohne Applaus.",
   "Lass in den Raunächten den Druck los, immer alles im Griff haben zu müssen.",
   "Deine Nacht ist die achte – Übergang & Neubeginn, die Silvesternacht. Passender geht's nicht."],
  "Druck", "Damit sind alle zwölf Zeichen durch. Die 13. Nacht, Vollendung & Segen, gehört euch allen. Heute ist der letzte Tag, um dich für meine Raunacht-Begleitung anzumelden – Link in der Bio."),
]

# Abend-Slot: Kartentisch (gefilmt) oder fertige Reels
ABEND = {
 "2026-12-11": ("K1", "Wer ich bin – und warum ich Karten lege", "kartentisch",
   ["Einstieg (vor der Kamera, Kerze an): „Ich bin Skadi. Und ich lege Karten nicht, um dir deine Zukunft zu verkaufen.“",
    "Wie du zum Kartenlegen gekommen bist (2–3 Sätze, ehrlich und persönlich).",
    "Wofür Karten für dich da sind: Spiegel, Impuls, Klarheit – du entscheidest selbst.",
    "Was man hier findet: Sternzeichen, Rituale, Raunächte, ehrliche Legungen.",
    "Abschluss: „Wenn du das magst, bleib. Ich freu mich, dass du da bist.“"],
   "Dieses Video oben im Profil anpinnen."),
 "2026-12-12": ("K2", "So bereite ich eine Raunacht-Legung vor", "kartentisch",
   ["Nur Hände und Tisch, ruhiger Sound: Tuch ausbreiten, Kerze anzünden, kurz räuchern.",
    "Karten mischen, die Raunachtskarten zeigen.",
    "Text einblenden: „Jede Legung mache ich mit voller Aufmerksamkeit – für eine Person.“",
    "Abschluss: Kerze, Karten liegen bereit. Text: „26 Legungen. 13 Nächte. Nur für dich.“"],
   "Wirkt ohne Sprechen – perfekt zum Vordrehen."),
 "2026-12-13": ("R", "Fertiges Reel: Checkliste vor dem 24.12.", "sternenzeit", [], "Liegt fertig auf der Handy-Seite. Um 20 Uhr LIVE: Wochenenergie & Fragen."),
 "2026-12-14": ("K3", "Antwort auf einen Kommentar", "kartentisch",
   ["Einen echten Kommentar aus der Serie auswählen (z. B. „Was ist mit Aszendent?“ oder „Gilt das auch für mich?“).",
    "Mit der Funktion „Mit Video antworten“ aufnehmen, 20–30 Sekunden, direkt in die Kamera.",
    "Ehrlich bleiben: „Dein Sonnenzeichen ist nur ein Teil von dir …“"],
   "Erst am Tag selbst drehen, je nach Kommentaren."),
 "2026-12-15": ("K4", "Letzter Tag Frühbucher: Das steckt im Raunacht-Paket", "kartentisch",
   ["Einstieg: „Heute ist der letzte Tag für den Frühbucherpreis – und ich will dir ehrlich zeigen, was du bekommst.“",
    "E-Book kurz in die Kamera halten oder auf dem Tablet zeigen.",
    "„Jede Nacht ziehe ich eine Karte für die Energie des Tages und eine für deinen Monat – 26 Legungen.“",
    "„Ich mache das nicht für hundert Leute gleichzeitig. Darum sind die Plätze begrenzt.“",
    "Abschluss: „99 € bis heute Nacht, danach 111 €. Link in der Bio.“"],
   ""),
 "2026-12-16": ("R", "Fertiges Reel: Räuchern in den Raunächten", "sternenzeit", [], "Liegt fertig auf der Handy-Seite."),
 "2026-12-17": ("K5", "Ich ziehe eine Karte für jedes Element", "kartentisch",
   ["Vier Stapel: Feuer, Erde, Luft, Wasser. Pro Element eine Karte aufdecken und in 1–2 Sätzen deuten.",
    "Einblendung pro Karte: „🔥 Feuer: …“ usw.",
    "Abschluss: „Welches Element bist du? Schreib's in die Kommentare.“"],
   "Echte Legung, gern in einem Take."),
 "2026-12-18": ("K6", "Raunächte: Was ist Brauch, was Volksglaube?", "kartentisch",
   ["„Ich sag dir was, das viele nicht sagen: Das 13-Wünsche-Ritual ist kein uralter Brauch.“",
    "Unterschied erklären: belegt (Mittwinter, Jól), Volksglaube (Wilde Jagd, keine Wäsche), moderne Praxis (13 Wünsche).",
    "„Und trotzdem wirkt es – weil es dir hilft, hinzuschauen, was du wirklich willst.“",
    "Abschluss: „Genau so habe ich mein Buch geschrieben: ehrlich.“"],
   "Baut am meisten Vertrauen auf – direkt in die Kamera."),
 "2026-12-19": ("K7", "Ein Blick in mein E-Book", "kartentisch",
   ["Durch das E-Book blättern (Tablet oder Ausdruck), Kapitel kurz zeigen.",
    "Bei der Seite für die 1. Raunacht stoppen: Thema, Loslass-Impuls, Affirmation vorlesen.",
    "Abschluss: „14,90 € – sofort zum Download. Link in der Bio.“"],
   ""),
 "2026-12-20": ("R", "LIVE um 20 Uhr: Raunacht-Fragen & offene Plätze", "kartentisch", [], "Davor kurze Story oder Ankündigung: „Heute 20 Uhr live“."),
 "2026-12-21": ("R", "Fertiges Reel: Heute ist Yule", "sternenzeit", [], "Liegt fertig auf der Handy-Seite."),
 "2026-12-22": ("K8", "Letzter Buchungstag: So läuft die 1. Nacht mit mir", "kartentisch",
   ["„Heute ist der letzte Tag, an dem du dich anmelden kannst.“",
    "Den Ablauf der Heiligen Nacht zeigen: Karte für die Tagesenergie ziehen und erklären, wie die Legung zu dir kommt.",
    "„Am 24. geht's los. Ich freu mich auf dich.“"],
   ""),
}

TAGS_BASE = ["#sternzeichen", "#raunächte", "#rauhnächte", "#astrologie", "#horoskop", "#loslassen"]

pins, md = [], []
md += ["# Drehplan: „12 Zeichen vor den Raunächten“",
       "",
       "Serie vom **11. bis 22.12.**, jeden Tag ein Sternzeichen. Das letzte Zeichen (Steinbock) kommt am Buchungsschluss, dem 22.12.",
       "",
       "## So greifen die 3 Säulen ineinander (pro Tag 3 Posts)",
       "",
       "| Uhrzeit | Säule | Inhalt |",
       "|---|---|---|",
       "| 07:30 | 🌙 Sternenzeit | **Sternzeichen-Video** (gefilmt, diese Serie) |",
       "| 19:30 | ❤️ Herz & Loslassen | Spruch im Foto-Modus (fertig, Spruch-Serie) |",
       "| 20:30 | 🃏 Am Kartentisch / 🌙 | Kartentisch-Video (gefilmt) oder fertiges Raunacht-Reel |",
       "",
       "Über die 12 Tage: Sternenzeit 15 Posts (42 %), Herz 12 (33 %), Kartentisch 9 (25 %). Das trifft die Mischung 40/35/25.",
       "",
       "## Drehtermine (vordrehen in 2 Sitzungen)",
       "",
       "**Sitzung 1 – heute Abend oder morgen früh (ca. 90 Min., Outfit A):**",
       "Schütze, Widder, Löwe, Stier, Jungfrau, Zwillinge + K1 „Wer ich bin“ + K2 „Legung vorbereiten“",
       "",
       "**Sitzung 2 – Sonntag, 13.12., tagsüber (ca. 90 Min., Outfit B):**",
       "Waage, Wassermann, Krebs, Skorpion, Fische, Steinbock + K5 „Karte pro Element“ + K6 „Brauch oder Volksglaube“ + K7 „Blick ins E-Book“",
       "",
       "**Am Tag selbst (kurz, spontan):** K3 (Antwort auf einen Kommentar, 14.12.), K4 (Frühbucher, 15.12.), K8 (letzter Buchungstag, 22.12.)",
       "",
       "### Set & Technik",
       "- Handy hochkant auf Augenhöhe, Licht von vorn (Fenster oder Ringlicht), dazu warm die Kerze",
       "- Im Hintergrund: dunkles Tuch, Kerzen, Tannenzweig, deine Karten. Bei allen 12 Zeichen gleich, das schafft Wiedererkennung",
       "- Pro Zeichen 30–40 Sekunden. Zwischen den Sätzen kurz Pause lassen, das erleichtert den Schnitt",
       "- Erst den Einstiegssatz 2–3 Mal aufnehmen und den stärksten nehmen. Die ersten 2 Sekunden entscheiden",
       "- **B-Roll gleich mitdrehen** (je 5 Sekunden): Karten mischen, Kerze anzünden, Räucherwerk, Hand schreibt ins Journal, Tee einschenken, Schnee oder Fenster. Das legst du später über die Videos",
       "",
       "### Schnitt in der App (CapCut oder TikTok)",
       "- Den Einstiegssatz als großen Text oben ins Bild, in den ersten 2 Sekunden",
       "- Untertitel automatisch erzeugen lassen und Tippfehler prüfen",
       "- Einblendung bei der Raunacht: „Deine Nacht: X · Thema · Datum“",
       "- Ruhigen Trend-Sound leise darunterlegen (ca. 10 %)",
       "- Titelbild: das passende Bild von der Handy-Seite als Cover wählen (alle 12 im gleichen Look)",
       "",
       f"**Abschlusssatz in jedem Video:** „{SIG}“",
       "",
       "---",
       "",
       "## Tagesplan mit Skripten",
       ""]

for i, (d, name, glyph, el, nr, thema, ndat, monat, hook, script, los, cta) in enumerate(Z, 1):
    wd = WT[date.fromisoformat(d).weekday()]
    tags = [f"#{name.lower()}", f"#{name.lower()}frau", "#sternzeichen", "#raunächte", "#astrologie", "#horoskop", "#loslassen"]
    caption = (f"{name} {glyph} – das darfst du vor den Raunächten loslassen. "
               f"Teil {i}/12 meiner Serie „12 Zeichen vor den Raunächten“. "
               f"Bist du {name} oder hast du eine {name} in deinem Leben? Markier sie 👇 "
               f"Speichere dir das Video für deine {nr}. Raunacht.")
    ak, atitel, asaeule, askript, anote = ABEND[d]
    md += [f"### {wd} {d[8:10]}.{d[5:7]}. · Teil {i}/12: {name} {glyph} ({el})", "",
           f"**07:30 · 🌙 Sternenzeit – {name}** · Cover: `pins/{i:02d}-{d}.png`", "",
           f"**Einstieg (Text + erster Satz):** „{hook}“", "",
           "**Skript (vor der Kamera):**"]
    md += [f"{k}. {s}" for k, s in enumerate(script, 1)]
    md += [f"{len(script)+1}. {cta}", f"{len(script)+2}. „{SIG}“", "",
           f"**Einblendungen:** „{name} {glyph}“ · „Loslassen: {los}“ · „Deine Nacht: {nr} · {thema} · {ndat}“", "",
           f"**Caption:** {caption}", "", f"**Hashtags:** {' '.join(tags)}", "",
           f"**Kommentar anpinnen:** „Deine {nr}. Raunacht ({ndat}) steht für den {monat}. Im E-Book findest du ihre Journalseite – Link in der Bio 🌙“", "",
           "**19:30 · ❤️ Herz & Loslassen** – Spruch des Tages aus der Spruch-Serie (fertig)", ""]
    emo = {"kartentisch": "🃏 Am Kartentisch", "sternenzeit": "🌙 Sternenzeit"}[asaeule]
    md += [f"**20:30 · {emo} – {atitel}**" + (f" ({ak})" if ak != "R" else "")]
    if askript:
        md += [""] + [f"- {s}" for s in askript]
    if anote:
        md += ["", f"_{anote}_"]
    md += ["", "---", ""]
    pins.append({
        "date": d, "time": "07:30", "theme": "tanne", "glyph": glyph,
        "kicker": f"12 Zeichen vor den Raunächten · Teil {i}/12",
        "title": name, "subline": "Das darfst du loslassen",
        "footer": f"Deine Nacht: {nr} · {thema}\n{ndat} · steht für {monat}",
        "label": f"Sternzeichen-Serie {i}/12 (gefilmt)", "board": "TikTok & Instagram (Reel, selbst gefilmt)",
        "title_long": hook,
        "description": f"{caption}\n\n{' '.join(tags)}",
        "alt_text": f"Titelbild {name} {glyph}, Teil {i} der Serie 12 Zeichen vor den Raunächten",
        "link_type": "blog",
        "link_hint": f"Skript im Drehplan (Teil {i}). Einstieg: „{hook}“",
        "link": "",
    })
for p in pins:
    p["title"], p["cover_title"] = p["title_long"], p["title"]
plan = {"title": "12 Zeichen vor den Raunächten", "renderer": "cover",
        "intro": "Gefilmte Sternzeichen-Serie, 11.–22.12., je 07:30 Uhr. Titelbilder = Cover für TikTok/Reels.",
        "pins": pins}
here = Path(__file__).parent
(here / "plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
(here / "DREHPLAN.md").write_text("\n".join(md), encoding="utf-8")
print(len(pins), "Zeichen")
