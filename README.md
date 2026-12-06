# zadanie-2-python-MKocan
PROJEKT: Zadanie 2 - Smart technologie vo vyrobe

1. POZIADAVKY
- Python 3.x (odporucany Python 3.10 alebo novsi)
- Kniznica matplotlib (tkinter a random su sucastou standardnej kniznice Pythonu)

2. PRIPRAVA PROSTREDIA (Windows / PowerShell)
Otvorte terminal v korenovom priecinku projektu a zadajte:

py -m venv .venv

.\.venv\Scripts\Activate.ps1

python -m pip install --upgrade pip

python -m pip install matplotlib

Poznamka: Ak PowerShell zablokuje aktivaciu skriptu (Execution Policy), pouzite v aktualnom okne:
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1

3. SPUSTENIE APLIKACIE
Vo VS Code vyberte interpreter z .venv a spustite hlavny skript,
alebo v aktivovanom terminali v korenovom priecinku projektu zadajte:

python main.py

4. FUNKCIE A OVLADANIE APLIKACIE
Aplikacia pri spusteni automaticky vygeneruje 60 nahodnych hodnot v rozsahu
15.0 az 85.0, zoradi ich, vypocita statistiky a vykresli porovnavaci graf:
- Horny panel: zobrazenie poctu prvkov (60), minima, maxima a priemeru
- Stredny panel: zadanie lubovolneho cisla x (predvyplnene 25, podporuje aj
  desatinnu ciarku) a tlacidlo "Vypocitaj" na vypocet funkcie vzorec(x)
- Spodny panel: graf porovnavajuci zoradene povodne hodnoty a vypocitane
  hodnoty podla vzorca

5. UPRAVA VZORCA
- Vlastny vzorec upravte vo funkcii vzorec(x: float) -> float na zaciatku skriptu.

