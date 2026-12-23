
"""Hämtar historiska händelser till projektet OnceUponYou."""

from datetime import date
import requests


def get_historical_events(birth_date):
    """
    Hämtar historiska händelser från Wikimedia API.

    Parameter:
        birth_date: Födelsedatum i formatet ÅÅÅÅ-MM-DD.

    Returnerar:
        En lista med årtal och beskrivningar av historiska händelser.
    """

    # Hämtar månad och dag från födelsedatumet
    birthday = date.fromisoformat(birth_date)
    month_day = birthday.strftime("%m/%d")

    # Skapar URL till Wikimedia API
    url = "https://en.wikipedia.org/api/rest_v1/feed/onthisday/events/"
    url = url + month_day

    headers = {
        "User-Agent": "OnceUponYou/1.0 (https://github.com/Figure5ive/OnceUponYou)"
    }

    # Hämtar data från API
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        data = response.json()
    except requests.RequestException:
        raise RuntimeError("Kunde inte hämta historiska händelser.")

    events = []

    # Hämtar årtal och beskrivning för varje händelse
    if not isinstance(data, dict) or not isinstance(data.get("events"), list):
        raise RuntimeError("Wikimedia returnerade ett oväntat svar.")

    for event in data["events"]:
        year = event.get("year")
        text = event.get("text")

        if year is not None and text:
            item = {
                "year": year,
                "text": text.strip()
            }

            # Tar bort tomma texter och undviker dubbletter
            if item["text"] and item not in events:
                events.append(item)

    return events
