# 

\# ForwardJuntos \- Uitgelegd voor Ma 🌉

\> Deze repo legt op een kinderlijk eenvoudige manier uit   
\> waarom ik Twingate, Docker en CodeRabbit gebruik voor mijn project.

\#\# Bestanden

\- 🌐 \`index.html\` — Open in je browser voor een mooie visuele uitleg  
\- 📄 \`data.json\` — Alle informatie gestructureerd opgeslagen  
\- 🐍 \`ma\_uitleg.py\` — Een Python script dat de uitleg voorleest

\#\# Hoe te bekijken

\#\#\# Optie 1: De website (mooiste\!)  
Open \`index.html\` in je browser, of bekijk het via GitHub Pages.

\#\#\# Optie 2: Het Python script  
\`\`\`bash  
python ma\_uitleg.py  
\#\!/usr/bin/env python3  
"""  
ForwardJuntos \- Uitgelegd voor Ma 🌉  
Een vriendelijk Python-script dat de JSON-data voorleest in de terminal.  
"""

import json  
import os  
import time

def laad\_data():  
    """Laad de JSON data uit hetzelfde mapje."""  
    script\_dir \= os.path.dirname(os.path.abspath(\_\_file\_\_))  
    json\_path \= os.path.join(script\_dir, "data.json")  
      
    with open(json\_path, "r", encoding="utf-8") as f:  
        return json.load(f)

def druk\_af(tekst, snelheid=0.03):  
    """Typ de tekst alsof iemand het voorleest."""  
    for char in tekst:  
        print(char, end="", flush=True)  
        time.sleep(snelheid)  
    print()

def scheidingslijn():  
    print("\\n" \+ "═" \* 60 \+ "\\n")

def toon\_project(data):  
    """Toon het project overzicht."""  
    project \= data\["project"\]  
    print("🌉" \* 20\)  
    druk\_af(f"\\n  {project\['naam'\]}")  
    druk\_af(f"  '{project\['betekenis'\]}'")  
    druk\_af(f"\\n  Een project van {project\['maker'\]}")  
    druk\_af(f"  Doel: {project\['doel'\]}")  
    print("\\n" \+ "" \* 20\)

def toon\_tool(tool, nummer):  
    """Toon één tool met al zijn info."""  
    scheidingslijn()  
    druk\_af(f"  {tool\['emoji'\]}  {nummer}. {tool\['naam'\]}")  
    druk\_af(f"     Categorie: {tool\['categorie'\]}")  
    scheidingslijn()  
      
    druk\_af("   Metafoor:")  
    druk\_af(f"     {tool\['metafoor'\]}")  
    print()  
      
    druk\_af("  💡 Uitleg:")  
    druk\_af(f"     {tool\['uitleg'\]}")  
    print()  
      
    druk\_af("  🎯 Waarom gebruikt Dominique dit?")  
    druk\_af(f"     {tool\['waarom'\]}")  
    print()  
      
    druk\_af("  ❓ Ma's vraag:")  
    druk\_af(f"     \\"{tool\['ma\_vraag'\]}\\"")  
    print()  
      
    druk\_af("  💬 Dominique's antwoord:")  
    druk\_af(f"     {tool\['ma\_antwoord'\]}")

def toon\_boodschap(data):  
    """Toon de persoonlijke boodschap."""  
    scheidingslijn()  
    boodschap \= data\["boodschap\_voor\_ma"\]  
    druk\_af("  💌 Een boodschap voor Ma")  
    scheidingslijn()  
    druk\_af(f"  Vraag: \\"{boodschap\['vraag'\]}\\"")  
    print()  
    druk\_af(f"  Antwoord: {boodschap\['antwoord'\]}")  
    scheidingslijn()

def main():  
    print("\\n" \+ "🎁" \* 30\)  
    druk\_af("\\n  Hallo Ma\! 👋")  
    druk\_af("  Ik heb dit speciaal voor jou gemaakt.")  
    druk\_af("  Dit is waarom ik deze tools gebruik voor ForwardJuntos.")  
    print("🎁" \* 30\)  
      
    data \= laad\_data()  
    time.sleep(1)  
      
    toon\_project(data)  
    time.sleep(1)  
      
    for i, tool in enumerate(data\["tools"\], 1):  
        toon\_tool(tool, i)  
        time.sleep(0.5)  
      
    toon\_boodschap(data)  
      
    druk\_af("\\n  ❤️  Ik hou van je, Ma\!")  
    druk\_af("  \- Dominique\\n")

if \_\_name\_\_ \== "\_\_main\_\_":  
    main()  
