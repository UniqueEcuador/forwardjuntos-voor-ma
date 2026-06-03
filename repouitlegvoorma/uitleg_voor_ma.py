#!/usr/bin/env python3
"""
ForwardJuntos — Uitgelegd voor Ma 🌉

Een vriendelijk Python-script dat de JSON-data voorleest in de terminal.
Draai het met: python uitleg_voor_ma.py

Verbeteringen t.o.v. v1:
- Type hints voor leesbaarheid
- Nette foutafhandeling als data.json ontbreekt
- Aparte snelheid voor titels vs. gewone tekst
- Kleur-ondersteuning via ANSI codes (werkt op Windows 10+ en macOS)
- Schone code zonder dubbele lege regels
"""

import json
import os
import sys
import time


# ── Kleuren (werken op Windows 10+, macOS en Linux) ──────────────────────────
RESET  = "\033[0m"
GROEN  = "\033[92m"
BLAUW  = "\033[94m"
GEEL   = "\033[93m"
ROZE   = "\033[95m"
GRIJS  = "\033[90m"
VET    = "\033[1m"


def laad_data() -> dict:
    """Laad de JSON data uit hetzelfde mapje."""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    json_pad = os.path.join(script_dir, "data.json")

    if not os.path.exists(json_pad):
        print(f"\n❌  Kan data.json niet vinden in: {script_dir}")
        print("    Zorg dat data.json naast dit script staat.\n")
        sys.exit(1)

    try:
        with open(json_pad, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError as e:
        print(f"\n❌  data.json bevat een fout: {e}\n")
        sys.exit(1)


def druk_af(tekst: str, snelheid: float = 0.025, kleur: str = "") -> None:
    """Typ de tekst letter voor letter, als iemand die voorleest."""
    for char in (kleur + tekst + (RESET if kleur else "")):
        print(char, end="", flush=True)
        time.sleep(snelheid)
    print()


def scheidingslijn(karakter: str = "═", breedte: int = 60) -> None:
    print(f"\n{GRIJS}{karakter * breedte}{RESET}\n")


def toon_welkom() -> None:
    """Openingsscherm."""
    print(f"\n{'🎁' * 20}")
    druk_af("\n  Hallo Ma! 👋", snelheid=0.04, kleur=VET)
    druk_af("  Ik heb dit speciaal voor jou gemaakt.")
    druk_af("  Dit is waarom ik deze tools gebruik voor ForwardJuntos.")
    print(f"{'🎁' * 20}\n")
    time.sleep(0.8)


def toon_project(data: dict) -> None:
    """Toon het project-overzicht."""
    p = data["project"]
    print(f"{'🌉' * 15}")
    druk_af(f"\n  {VET}{p['naam']}{RESET}", snelheid=0.05, kleur=GROEN)
    druk_af(f"  '{p['betekenis']}'", kleur=GRIJS)
    druk_af(f"\n  Een project van {p['maker']}")
    druk_af(f"  Doel: {p['doel']}")
    print(f"\n{'🌉' * 15}")
    time.sleep(0.8)


def toon_tool(tool: dict, nummer: int) -> None:
    """Toon één tool met alle uitleg."""
    scheidingslijn()
    druk_af(
        f"  {tool['emoji']}  {nummer}. {tool['naam']}   [{tool['categorie']}]",
        snelheid=0.04,
        kleur=VET + BLAUW,
    )
    scheidingslijn(karakter="─")

    druk_af("  🖼️  Metafoor:", kleur=GEEL)
    druk_af(f"     {tool['metafoor']}")
    print()

    druk_af("  💡 Uitleg:", kleur=GEEL)
    druk_af(f"     {tool['uitleg']}")
    print()

    druk_af("  🎯 Waarom gebruikt Dominique dit?", kleur=GEEL)
    druk_af(f"     {tool['waarom']}")
    print()

    druk_af("  ❓ Ma's vraag:", kleur=ROZE)
    druk_af(f'     "{tool["ma_vraag"]}"', kleur=ROZE)
    print()

    druk_af("  💬 Dominique's antwoord:", kleur=GROEN)
    druk_af(f"     {tool['ma_antwoord']}")

    time.sleep(0.4)


def toon_boodschap(data: dict) -> None:
    """Toon de persoonlijke boodschap onderaan."""
    scheidingslijn()
    b = data["boodschap_voor_ma"]
    druk_af("  💌  Een boodschap voor Ma", snelheid=0.05, kleur=VET + ROZE)
    scheidingslijn(karakter="─")
    druk_af(f'  Vraag: "{b["vraag"]}"', kleur=GRIJS)
    print()
    druk_af(f"  Antwoord: {b['antwoord']}")
    scheidingslijn()


def main() -> None:
    toon_welkom()

    data = laad_data()

    toon_project(data)

    for i, tool in enumerate(data["tools"], start=1):
        toon_tool(tool, i)

    toon_boodschap(data)

    druk_af("\n  ❤️   Ik hou van je, Ma!", snelheid=0.05, kleur=VET + ROZE)
    druk_af(f"  — Dominique\n", kleur=GRIJS)


if __name__ == "__main__":
    main()
