# ForwardJuntos — Uitgelegd voor Ma 💌

Een vriendelijk terminal-script dat uitlegt waarom Dominique bepaalde
developer-tools gebruikt voor het **ForwardJuntos** project —
geschreven in taal die iedereen begrijpt.

---

## Wat doet het?

Het script leest `data.json` in en toont stap voor stap:

- Wat ForwardJuntos is en waarvoor het dient
- Uitleg van drie tools (Twingate, Docker, CodeRabbit) in gewone taal
- Metaforen en antwoorden op de meest gestelde vragen
- Een persoonlijke boodschap

Alles wordt letter voor letter getypt — zoals iemand die het voorleest.

---

## Hoe draaien?

**Vereiste:** Python 3.8 of nieuwer (geen extra packages nodig).

```bash
# 1. Ga naar de map
cd forwardjuntos-voor-ma

# 2. Draai het script
python uitleg_voor_ma.py
```

Op Windows kun je ook dubbelklikken op `uitleg_voor_ma.py` als Python
is geïnstalleerd en `.py` bestanden gekoppeld zijn aan Python.

---

## Bestanden

| Bestand             | Wat het is                                    |
|---------------------|-----------------------------------------------|
| `uitleg_voor_ma.py` | Het script dat alles voorleest in de terminal |
| `data.json`         | De inhoud: teksten, metaforen, uitleg         |
| `README.md`         | Dit bestand                                   |

---

## Aanpassen

Wil je de teksten wijzigen? Open `data.json` in een teksteditor
(Kladblok werkt prima) en pas de waarden aan. Het script pikt de
wijzigingen automatisch op bij de volgende keer draaien.

---

## Kleuren

Het script gebruikt ANSI kleuren die werken op:

- Windows 10 en nieuwer (Terminal / PowerShell)
- macOS Terminal
- Linux

Op oudere Windows-versies verschijnen de kleuren als kleine
code-tekens — de tekst is dan gewoon leesbaar, alleen zonder kleur.

---

*Gemaakt met ❤️ door Dominique · ForwardJuntos · Juni 2026*
