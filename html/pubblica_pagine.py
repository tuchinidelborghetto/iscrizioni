import os
import json
import firebase_admin
from firebase_admin import credentials, firestore

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

if os.environ.get("FIREBASE_SERVICE_ACCOUNT"):
    cred_dict = json.loads(os.environ["FIREBASE_SERVICE_ACCOUNT"])
    cred = credentials.Certificate(cred_dict)
else:
    cred = credentials.Certificate("serviceAccountKey.json")

firebase_admin.initialize_app(cred)
db = firestore.client()

# 2. I file HTML sono nella stessa cartella dello script
CARTELLA_SORGENTI = BASE_DIR

# 3. Mappa dei documenti da creare nella collezione 'app_views'
pagine = {
    "menu_user": {"html_file": "menu_user.html", "js_file": None},
    "menu_admin": {"html_file": "menu_admin.html", "js_file": None},
    "menu_mark": {"html_file": "menu_mark.html", "js_file": None},
    "adulti": {"html_file": "adulti.html", "js_file": None},
    "bambini": {"html_file": "bambini.html", "js_file": None},
    "banco": {"html_file": "banco.html", "js_file": None},
    "schermo": {"html_file": "schermo.html", "js_file": None},
    "ticket_finder": {"html_file": "ticket_finder.html", "js_file": None},
    "ticket_manuale": {"html_file": "ticket_manuale.html", "js_file": None},
    "accesso_speciale": {"html_file": "accesso_speciale.html", "js_file": None},
    "ticket": {"html_file": "ticket.html", "js_file": None}
}

for doc_id, files in pagine.items():
    percorso_html = os.path.join(CARTELLA_SORGENTI, files["html_file"])

    if not os.path.exists(percorso_html):
        print(f"[ATTENZIONE] File non trovato, saltato: {percorso_html}")
        continue

    with open(percorso_html, "r", encoding="utf-8") as f:
        contenuto_html = f.read()

    contenuto_js = ""
    if files.get("js_file"):
        percorso_js = os.path.join(CARTELLA_SORGENTI, files["js_file"])
        if os.path.exists(percorso_js):
            with open(percorso_js, "r", encoding="utf-8") as f:
                contenuto_js = f.read()

    # Carica o aggiorna il documento su Firestore (collezione 'app_views')
    db.collection("app_views").document(doc_id).set({
        "html": contenuto_html,
        "js": contenuto_js,
        "aggiornato_il": firestore.SERVER_TIMESTAMP
    })
    print(f"[OK] Pagina '{doc_id}' caricata su Firestore.")

print("Pubblicazione completata!")