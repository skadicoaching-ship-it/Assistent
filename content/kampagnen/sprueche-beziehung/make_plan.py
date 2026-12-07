"""15 Spruch-Bilder zu gescheiterten Beziehungen (TikTok-Foto / Insta-Story, 1080x1920), 1 pro Tag ab 7.12."""
import json
from datetime import date, timedelta
from pathlib import Path

TAGS = "#trennung #herzschmerz #loslassen #selbstliebe #beziehung #sprüche #fyp"
items = [
 ("pink",    "Die Löwin", "Sie vermisst ihn. / Aber sie vermisst / *sich* nicht mehr. / Und genau das / ist der Unterschied."),
 ("schwarz", "", "Ich hab dich nicht verloren. / Ich hab *mich* wiedergefunden."),
 ("orange",  "", "Man kann jemanden vermissen und trotzdem wissen, dass er *nicht* zurückkommen soll."),
 ("rot",     "Die Löwin", "Sie weint leise. Und steht trotzdem jeden Morgen *auf*."),
 ("lime",    "", "Du warst nicht mein Zuhause. Du warst nur der Ort, an dem ich *gewartet* habe."),
 ("kobalt",  "", "Ich wünsche dir alles Gute. / Nur nicht mehr *mit mir*."),
 ("gelb",    "", "Er hat sie / nicht gebrochen. / Er hat ihr nur gezeigt, / wie *stark* sie ist."),
 ("violett", "", "Vermissen ist okay. / Zurückgehen ist *keine Option*."),
 ("pink",    "", "Ich habe / um uns gekämpft. / *Allein*. / Das war / die Antwort."),
 ("tuerkis", "", "Echte Liebe fühlt sich nicht an wie *warten*."),
 ("orange",  "Die Löwin", "Sie hat nicht / aufgehört zu lieben. / Sie hat angefangen, / *sich selbst* / zu lieben."),
 ("schwarz", "", "Manche Menschen kommen als Lektion. / Nicht als *Zuhause*."),
 ("rot",     "", "Loslassen tut weh. / Festhalten tat *mehr* weh."),
 ("lime",    "", "Nicht jeder, der geht, nimmt etwas mit. Manche machen endlich *Platz*."),
 ("kobalt",  "Die Löwin", "Sie hat ihr Herz nicht verschlossen. Nur die Tür für die *Falschen*."),
]
captions = [
 "Wer kennt das? 🦁 Schreib ein 🖤, wenn du auch gerade loslässt.",
 "Manchmal ist das Ende der Anfang von dir. Speicher dir das für schwache Tage.",
 "Beides darf gleichzeitig wahr sein. 💔 Teil es mit der Freundin, die das gerade braucht.",
 "Stärke ist nicht, nicht zu weinen. Stärke ist, trotzdem weiterzugehen. 🦁",
 "Wartest du noch – oder lebst du schon wieder? Schreib's in die Kommentare.",
 "Kein Groll. Nur Abstand. 🕊️ Wer fühlt das?",
 "Was dich nicht hält, zeigt dir, was dich trägt. Speichern für später. 💪",
 "Lies das nochmal, wenn du ihm schreiben willst. 📵",
 "Eine Beziehung braucht zwei. Markiere jemanden, der das hören muss.",
 "Du verdienst jemanden, der bleibt – ohne dass du darum bitten musst. 🤍",
 "Die schönste Liebesgeschichte beginnt bei dir. 🦁 Speichern & weitersagen.",
 "Nicht jede Begegnung ist für immer – aber jede lehrt dich etwas. Was hat dich deine gelehrt?",
 "Wenn's wehtut, darfst du trotzdem gehen. 🖤 Schreib ein ✨, wenn du das gerade lernst.",
 "Leere ist nicht immer Verlust. Manchmal ist sie Raum für Neues. 🌱",
 "Offen bleiben, aber nicht für jeden. 🦁 Wer ist auch so eine Löwin?",
]
start = date(2026, 12, 7)
pins = []
for i, ((pal, kicker, text), cap) in enumerate(zip(items, captions)):
    pins.append({
        "date": (start + timedelta(days=i)).isoformat(), "time": "19:30", "palette": pal, "kicker": kicker,
        "text": text, "label": "TikTok-/Insta-Foto", "board": "TikTok & Instagram (Foto-Post)",
        "title": text.replace("*", "").replace(" / ", " "),
        "description": f"{cap}\n\n{TAGS}",
        "alt_text": "Spruch in großer Schrift auf knalligem Hintergrund: " + text.replace("*", "").replace(" / ", " "),
        "link_type": "blog",
        "link_hint": "Kein Link nötig – als TikTok-Foto oder Insta-Story posten, Trend-Sound wählen",
        "link": "",
    })
plan = {"title": "Sprüche: Gescheiterte Beziehungen", "renderer": "spruch",
        "intro": "15 Spruch-Bilder (1080x1920) für TikTok-Foto-Posts und Instagram-Storys, je einer pro Tag ab 7.12. "
                 "Beim Posten einen ruhigen, emotionalen Trend-Sound wählen.",
        "pins": pins}
Path(__file__).with_name("plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(pins), "Sprüche")
