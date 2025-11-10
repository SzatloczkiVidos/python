import requests
import json

uj_auto = {
      "id": 5,
      "marka": "Toyota",
      "tipus": "Yaris",
      "evjarat": 2018,
      "kilometer": 15000,
      "motor": {
        "tipus": "benzin",
        "hengeruri": 1800,
        "teljesitmeny": 140,
        "uzemanyag": "benzin"
      },
      "felszereltseg": {
        "klima": False,
        "navigacio": True,
        "bőr": False,
        "parkolovalto": True,
        "kamera": False
      },
      "szin": "ezüst",
      "ajanlott_ar": 3000000,
      "allapot": "használt",
      "tulajdonosok_szama": 1,
      "regisztracio_datum": "2020-05-15",
      "megjegyzesek": "Kiváló állapotú, rendszeresen karbantartott."
    }
fejlec={'Content-Type': 'application/json'}
valasz = requests.post ("http://127.0.0.1:3000/autok", headers=fejlec, data=json.dumps(uj_auto))
print(valasz.status_code)

