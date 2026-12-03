"""Erzeugt plan.json der Video-Serie „Raunächte“ (8 Reels/TikToks, 1.–24.12.) mit Journal-Hinweis."""
import json
from pathlib import Path

CTA = "Mein Journal „Yule & die Raunächte“ findest du über den Link in der Bio"
TAGS = ["#raunächte", "#rauhnächte", "#yule", "#ritual", "#journaling", "#spiritualität", "#zwischendenjahren"]
SOUND_RUHIG = "Ruhiger Winter- oder Piano-Trend-Sound (in der App unter 'Beliebt'), Lautstärke ca. 10–15 %"

videos = [
 dict(date="2026-12-01", id="raunaechte-01-was-sind-raunaechte", format="card_meaning", theme="tanne",
  motif="sun", slide_motifs=["moon", "candle", "sun", "owl"],
  hook="Was sind eigentlich die Raunächte?",
  slides=[
   {"title": "Die Zeit zwischen den Jahren", "text": "Das alte Jahr ist noch nicht ganz vorbei, das neue noch nicht ganz da. Eine Zeit außerhalb der Zeit."},
   {"title": "Meist vom 24.12. bis 6.1.", "text": "Zwölf Nächte – und eine 13. Nacht der Vollendung. Es gibt aber mehrere Zählweisen."},
   {"title": "Jede Nacht steht für einen Monat", "text": "Die erste für den Januar, die zweite für den Februar … Ein Spiegel für dein neues Jahr."},
   {"title": "Räuchern, Wünschen, Träumen", "text": "Und jeden Abend eine kleine Auszeit nur für dich – mit Kerze, Tee und Journal."}],
  caption="Feierst du die Raunächte dieses Jahr zum ersten Mal? Schreib ein 🕯 in die Kommentare – und speichere das Video, damit du am 24.12. vorbereitet bist.",
  hashtags=TAGS, sound_tip=SOUND_RUHIG,
  pinned_comment="Alles über Yule, die Raunächte und ein Journal für alle 13 Nächte findest du in meinem Begleitbuch – Link in der Bio ✨"),
 dict(date="2026-12-04", id="raunaechte-02-pick-a-card", format="pick_a_card", theme="schwarzgold",
  hook="Welche Raunacht-Botschaft brauchst du jetzt?",
  cards=[
   {"pile": 1, "name": "Loslassen & Vergebung", "message": "Du darfst etwas ablegen, das dich schon zu lange beschwert. Vergeben heißt: dich selbst freimachen."},
   {"pile": 2, "name": "Wünsche & Visionen", "message": "Ein Traum, den du kleingeredet hast, will zurück. Erlaub dir, wieder groß zu denken."},
   {"pile": 3, "name": "Kraft & Mut", "message": "Du bist mutiger, als du denkst. Wofür willst du deine Kraft im neuen Jahr einsetzen?"}],
  caption="1, 2 oder 3 – welche Karte hast du gezogen? 🌙 Schreib's in die Kommentare. Diese Themen gehören zu drei der 13 Raunächte.",
  hashtags=["#pickacard", "#raunächte", "#rauhnächte", "#kartenlegen", "#tarotdeutsch", "#spiritualität", "#yule"],
  sound_tip="Mystischer, ruhiger Trend-Sound (Ambient/Chor), Lautstärke ca. 10–15 %",
  pinned_comment="Alle 13 Raunacht-Themen mit Loslass-Impuls und Affirmation findest du in meinem Journal – Link in der Bio 🦉"),
 dict(date="2026-12-07", id="raunaechte-03-13-wuensche", format="ritual_steps", theme="yule",
  motif="candle", slide_motifs=["candle", "moon", "candle", "sun"],
  hook="Das 13-Wünsche-Ritual in 4 Schritten",
  slides=[
   {"title": "13 Wünsche aufschreiben", "text": "Vor dem 24. Dezember. Positiv, in der Gegenwart und nur für dich formuliert."},
   {"title": "Falten und sammeln", "text": "Alle Zettel gleich falten, sodass du sie nicht mehr unterscheiden kannst. In eine schöne Schale legen."},
   {"title": "Jede Raunacht einen verbrennen", "text": "Ungelesen, sicher in einer feuerfesten Schale. Du übergibst diesen Wunsch dem Leben."},
   {"title": "Der 13. Wunsch", "text": "Am 6. Januar öffnest du den letzten Zettel. Um diesen Wunsch kümmerst du dich selbst."}],
  caption="Machst du das 13-Wünsche-Ritual dieses Jahr? 🔥 Speichere dir die Anleitung – die Wünsche schreibst du am besten noch vor dem 24.12.",
  hashtags=["#13wünsche", "#raunächte", "#rauhnächte", "#wünscheritual", "#ritual", "#manifestieren", "#journaling"],
  sound_tip=SOUND_RUHIG,
  pinned_comment="Im Journal findest du eine Entwurfsseite für deine 13 Wünsche und Wunschkärtchen zum Ausschneiden – Link in der Bio ✨"),
 dict(date="2026-12-10", id="raunaechte-04-alte-regeln", format="card_meaning", theme="schwarzgold",
  motif="owl", slide_motifs=["moon", "owl", "candle", "moon"],
  hook="Diese alten Raunacht-Regeln kennt kaum jemand",
  slides=[
   {"title": "Keine Wäsche aufhängen", "text": "Die Wilde Jagd könnte sich darin verfangen. Praktisch: Waschen war im Winter eiskalte, harte Arbeit."},
   {"title": "Nichts verleihen", "text": "Wer in den Raunächten etwas verlieh, „verlieh sein Glück“ für das ganze Jahr."},
   {"title": "Keine Türen knallen", "text": "Das brachte Streit und Unwetter ins Haus. Eine Mahnung zu Rücksicht und Frieden."},
   {"title": "Nicht in die Nacht pfeifen", "text": "Es lockte Geister und die Wilde Jagd an. Lieber ein Licht ins Fenster stellen."}],
  caption="Welche Regel kanntest du schon? 👀 Und hältst du dich an das Waschverbot? Schreib's in die Kommentare.",
  hashtags=["#raunächte", "#rauhnächte", "#wildejagd", "#altebräuche", "#volksglaube", "#yule", "#witchtok"],
  sound_tip="Düsterer, mystischer Trend-Sound (Folk/Ambient), Lautstärke ca. 10–15 %",
  pinned_comment="Was hinter jeder Regel steckt – Volksglaube und praktischer Grund – liest du in meinem Journal. Link in der Bio 🌙"),
 dict(date="2026-12-13", id="raunaechte-05-checkliste", format="ritual_steps", theme="tanne",
  motif="candle", slide_motifs=["moon", "candle", "sun", "moon", "candle"],
  hook="Mach das vor dem 24.12. – für ruhige Raunächte",
  slides=[
   {"title": "Aufräumen & Wäsche waschen", "text": "Alles, was du bis zum 6. Januar brauchst. Dann darf die Waschmaschine ruhen."},
   {"title": "Zurückgeben & abschließen", "text": "Ausgeliehenes zurückbringen, Unerledigtes beenden – oder bewusst aufs neue Jahr verschieben."},
   {"title": "13 Wünsche aufschreiben", "text": "Ein ruhiger Abend, eine Kerze, und dann deine Wünsche fürs neue Jahr."},
   {"title": "Alles bereitlegen", "text": "Kerzen, Räucherwerk, eine feuerfeste Schale mit Sand und dein Journal mit Stift ans Bett."},
   {"title": "Kalender leeren", "text": "Wo kannst du Termine streichen? Die Raunächte sind ein Geschenk an dich."}],
  caption="Was steht noch auf deiner Liste vor den Raunächten? 📝 Speichere dir das Video und hak ab!",
  hashtags=["#raunächtevorbereiten", "#rauhnächte", "#checkliste", "#selfcare", "#zwischendenjahren", "#ritual", "#journaling"],
  sound_tip=SOUND_RUHIG,
  pinned_comment="Die komplette Checkliste und was du für die Raunächte brauchst, steht in meinem Journal – Link in der Bio 🕯"),
 dict(date="2026-12-16", id="raunaechte-06-raeuchern", format="ritual_steps", theme="yule",
  motif="sun", slide_motifs=["moon", "candle", "sun", "candle"],
  hook="So räucherst du in den Raunächten – sicher & einfach",
  slides=[
   {"title": "Deine Grundmischung", "text": "Weihrauch, Wacholder, Beifuß, Fichtenharz und etwas Lavendel. Harze im Mörser zerstoßen."},
   {"title": "Lüften und ankommen", "text": "Kurz lüften, Innentüren öffnen, durchatmen und deine Absicht formulieren."},
   {"title": "Im Uhrzeigersinn", "text": "An der Eingangstür beginnen und langsam durch alle Räume gehen. Am Ende Fenster öffnen."},
   {"title": "Ohne Rauch geht's auch", "text": "Bei Haustieren, Babys oder Asthma: mit Klang, Kerzenlicht oder Kräuterwasser aus Rosmarin und Lorbeer."}],
  caption="Räucherst du in den Raunächten – oder lieber ohne Rauch? 🌿 Speichere dir die Anleitung. Bitte nie unbeaufsichtigt räuchern.",
  hashtags=["#räuchern", "#raunächte", "#rauhnächte", "#räuchermischung", "#ritual", "#hausreinigung", "#yule"],
  sound_tip="Ruhiger ASMR- oder Natur-Trend-Sound, Lautstärke ca. 10 %",
  pinned_comment="Das genaue Mischungsverhältnis und die Anleitung zum Ausräuchern findest du in meinem Journal – Link in der Bio ✨"),
 dict(date="2026-12-21", id="raunaechte-07-yule", format="ritual_steps", theme="tanne",
  motif="sun", slide_motifs=["moon", "candle", "candle", "sun"],
  hook="Heute ist Yule – die längste Nacht des Jahres",
  slides=[
   {"title": "Im Dunkeln beginnen", "text": "Alle Lichter aus. Spür die Stille der längsten Nacht und blick aufs Jahr zurück."},
   {"title": "Das erste Licht", "text": "Eine große Kerze anzünden: In der längsten Nacht wird das Licht neu geboren."},
   {"title": "Lichter der Dankbarkeit", "text": "An ihr Teelichter entzünden und bei jedem aussprechen, wofür du dankbar bist."},
   {"title": "Ein Samenkorn Licht", "text": "Ein Wort ins Journal: Was soll mit dem neuen Licht in deinem Leben wachsen?"}],
  caption="Feierst du heute Yule? ☀️ Schreib in die Kommentare, wofür du dieses Jahr dankbar bist. Ab heute werden die Tage wieder länger.",
  hashtags=["#yule", "#wintersonnenwende", "#raunächte", "#lichtritual", "#dankbarkeit", "#ritual", "#wintersolstice"],
  sound_tip="Warmer, feierlicher Trend-Sound (Chor, Glocken oder Piano), Lautstärke ca. 10–15 %",
  pinned_comment="Das ganze Yule-Ritual „Die Rückkehr des Lichts“ steht in meinem Journal – Link in der Bio 🕯"),
 dict(date="2026-12-24", id="raunaechte-08-erste-raunacht", format="card_meaning", theme="yule",
  motif="candle", slide_motifs=["sun", "moon", "candle"],
  hook="Heute Nacht beginnt die 1. Raunacht",
  slides=[
   {"title": "Wurzeln & Herkunft", "text": "Die Heilige Nacht steht für den Januar und für das, was dich trägt."},
   {"title": "Frag dich heute", "text": "Wofür bin ich meiner Familie dankbar? Und welche Muster möchte ich nicht weitertragen?"},
   {"title": "Deine Affirmation", "text": "Ich bin verwurzelt in allem Guten, das vor mir war, und frei, meinen eigenen Weg zu gehen."}],
  caption="Bist du bereit für die erste Raunacht? 🌲 Zünde heute ein Licht für deine Ahnen an – und schreib deinen ersten Wunschzettel ins Feuer.",
  hashtags=["#raunächte", "#rauhnächte", "#heiligenacht", "#ersteraunacht", "#journaling", "#affirmation", "#yule"],
  sound_tip="Sanfter, weihnachtlich-ruhiger Trend-Sound (Piano, Spieluhr), Lautstärke ca. 10 %",
  pinned_comment="Noch nicht vorbereitet? Mein Journal kannst du heute noch ausdrucken – für alle 13 Nächte. Link in der Bio ✨"),
]
videos.append(dict(date="2026-12-03", id="raunaechte-09-wieso-13-wuensche", format="card_meaning", theme="tanne",
  motif="candle", slide_motifs=["moon", "sun", "candle", "owl", "sun"],
  hook="Wieso wirkt das 13-Wünsche-Ritual so stark?",
  slides=[
   {"title": "Ehrlich gesagt: kein uralter Brauch", "text": "Es ist eine moderne Praxis, die alte Raunacht-Motive aufgreift: das Feuer, die zwölf Nächte, das Orakel, die Schwelle zum neuen Jahr."},
   {"title": "Wieso 13?", "text": "Zwölf Raunächte für zwölf Monate – und die 13. Nacht der Vollendung vom 5. auf den 6. Januar."},
   {"title": "Abgeben entlastet", "text": "Zwölf Wünsche übergibst du dem Feuer. Du musst nicht alles allein schaffen – du darfst vertrauen."},
   {"title": "Einer bleibt bei dir", "text": "Der letzte Wunsch wird dir wie ein Orakel zugeteilt. Um ihn kümmerst du dich selbst – dein klares Ziel fürs Jahr."},
   {"title": "Ein Fokus statt 20 Vorsätze", "text": "Die meisten Vorsätze sind im Februar vergessen. Und schon das Aufschreiben zeigt dir, was dir wirklich wichtig ist."}],
  caption="Wusstest du, warum es genau 13 Wünsche sind? 🔥 Schreib in die Kommentare, ob du das Ritual dieses Jahr machst – und speichere das Video für deine Vorbereitung.",
  hashtags=["#13wünsche", "#raunächte", "#rauhnächte", "#wünscheritual", "#ritual", "#zwischendenjahren", "#journaling"],
  sound_tip="Ruhiger, nachdenklicher Trend-Sound (Piano oder Ambient), Lautstärke ca. 10–15 %",
  pinned_comment="Wie du deine 13 Wünsche formulierst – mit Entwurfsseite und Wunschkärtchen zum Ausschneiden – steht in meinem Journal. Link in der Bio ✨"))
for v in videos:
    v["cta"] = CTA
    v["journal"] = {"kicker": "Dein Journal für die Raunächte", "title": "Yule & die Raunächte",
                    "sub": "13 Nächte · 13 Wünsche · Rituale & Wissen – zum Ausdrucken"}
plan = {"title": "Raunächte – Reels & TikToks mit Journal-Hinweis",
        "intro": "8 Hochkant-Videos vom 1. bis 24. Dezember, alle mit Hinweis auf das Journal „Yule & die Raunächte“. "
                 "Ton in der App wählen, Caption und Kommentar kopieren.",
        "videos": videos}
Path(__file__).with_name("plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(videos), "Videos")
