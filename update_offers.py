import json
from datetime import datetime, timedelta
from pathlib import Path

# Konfiguration deiner 4 Märkte in Münster
STORES = [
    {"id": "edeka", "name": "Edeka Hafenmarkt", "address": "Hansaring 52, 48155 Münster", "zip": "48155"},
    {"id": "rewe", "name": "Rewe Hansaring", "address": "Hansaring 59-65, 48155 Münster", "zip": "48155"},
    {"id": "lidl", "name": "Lidl Friedrich-Ebert-Straße", "address": "Friedrich-Ebert-Straße 17, 48153 Münster", "zip": "48153"},
    {"id": "dm", "name": "dm am Hansaring", "address": "Hansaring 52, 48155 Münster", "zip": "48155"},
]

def current_week_validity(days=5):
    """Erzeugt den aktuellen Gültigkeitszeitraum (Montag bis Samstag)."""
    today = datetime.now()
    monday = today - timedelta(days=today.weekday())
    end = monday + timedelta(days=days)
    return f"Mo., {monday.strftime('%d.%m.')} – Sa., {end.strftime('%d.%m.')}"

def fetch_offers_for_store(store):
    """
    Platzhalter-Schnittstelle für echte Prospekt-Daten.
    Hier kannst du später eine offizielle Angebots-API (z.B. Kaufda/Marktguru/Store-Feed)
    oder einen eigenen JSON-Import anbinden.
    """
    validity = current_week_validity(days=12 if store["id"] == "dm" else 5)
    sample_data = {
        "edeka": [
            {
                "id": "auto-e1",
                "store": "edeka",
                "category": "Kühlregal",
                "title": "Kerrygold Original Irische Butter",
                "price": "1,79 €",
                "oldPrice": "3,49 €",
                "discount": "-48%",
                "emoji": "🧈",
                "note": "250g Packung",
                "validity": validity,
                "variants": ["Ungesalzen", "Gesalzen"],
            }
        ],
        "rewe": [
            {
                "id": "auto-r1",
                "store": "rewe",
                "category": "Pflanzlich",
                "title": "Oatly Haferdrink",
                "price": "1,49 €",
                "oldPrice": "2,29 €",
                "discount": "-35%",
                "emoji": "🥛",
                "note": "1 Liter Packung",
                "validity": validity,
                "variants": ["Barista Edition", "Voll", "Halbfett"],
            }
        ],
        "lidl": [
            {
                "id": "auto-l1",
                "store": "lidl",
                "category": "Obst & Gemüse",
                "title": "Frische Heidelbeeren",
                "price": "1,89 €",
                "oldPrice": "3,29 €",
                "discount": "-42%",
                "emoji": "🫐",
                "note": "300g Schale",
                "validity": validity,
            }
        ],
        "dm": [
            {
                "id": "auto-d1",
                "store": "dm",
                "category": "Pflege",
                "title": "Balea Duschgel",
                "price": "0,65 €",
                "oldPrice": "0,95 €",
                "discount": "-31%",
                "emoji": "🧴",
                "note": "300ml Flasche",
                "validity": validity,
                "variants": ["Sensitiv", "Kokos & Nektarine", "Fresh Lime"],
            }
        ],
    }
    return sample_data.get(store["id"], [])

def main():
    all_offers = []
    for store in STORES:
        all_offers.extend(fetch_offers_for_store(store))

    output = {
        "updatedAt": datetime.now().isoformat(),
        "offers": all_offers,
    }
    Path("offers.json").write_text(json.dumps(output, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"offers.json erfolgreich aktualisiert ({len(all_offers)} Angebote).")

if __name__ == "__main__":
    main()
