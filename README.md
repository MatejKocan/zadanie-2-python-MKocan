# zadanie-2-python-MKocan
======================================================================
NÁZOV PROJEKTU: Zadanie 2 - Smart technológie vo výrobe
======================================================================

1. POPIS
Aplikácia v jazyku Python s grafickým rozhraním (tkinter), ktorá vygeneruje
60 náhodných hodnôt v rozsahu 15.0 až 85.0 (zaokrúhlených na 2 desatinné
miesta), zoradí ich, vypočíta základné štatistiky (počet prvkov, minimum,
maximum a priemer), prepočíta ich podľa funkcie vzorec(x) a zobrazí
porovnanie v grafe (matplotlib). Používateľ môže zároveň zadať vlastné
číslo x a vypočítať výsledok priamo v okne aplikácie.

2. POŽIADAVKY
- Python 3.x (odporúčaný Python 3.10 alebo novší)
- Vstavané moduly Pythonu: random, tkinter
- Externá knižnica: matplotlib

3. INŠTALÁCIA
1) Ulož Python súbor (napr. main.py) a tento súbor README.txt do
   jedného priečinka.
2) (Voliteľné) Vytvor a aktivuj virtuálne prostredie:
   python -m venv venv
   # Windows:
   venv\Scripts\activate
   # macOS / Linux:
   source venv/bin/activate
3) Nainštaluj knižnicu matplotlib:
   pip install matplotlib

Poznámka pre Linux: Ak chýba modul tkinter, nainštaluj balík
python3-tk (napr. sudo apt install python3-tk).

4. SPUSTENIE
Otvor terminál alebo príkazový riadok v priečinku s projektom a spusti:
python main.py
(prípadne python3 main.py na macOS / Linuxe)

5. POUŽITIE A PRÍKLAD
- Po spustení sa otvorí okno s rozmermi 820x620 px:
  * Horný panel zobrazí: Počet prvkov (60), Min, Max a Priemer.
  * Stredný panel obsahuje vstupné pole pre číslo x (predvyplnené "25"),
    tlačidlo "Vypočítaj" a textový výstup výsledku. Podporuje aj desatinnú
    čiarku (napr. 12,5), ktorú automaticky prevedie na bodku. Pri zadaní
    neplatného textu zobrazí chybové okno.
  * Spodný panel zobrazí čiarový graf porovnávajúci zoradené pôvodné
    hodnoty a hodnoty vypočítané funkciou vzorec(x).

Príklad výpočtu pre x = 25:
Vstup: 25
Vzorec: 2.5 * 25 + 10.0
Výstup: Výsledok pre x = 25.0: 72.5

Úprava vzorca:
Ak potrebuješ iný vzorec, uprav funkciu vzorec(x: float) -> float na
začiatku kódu.

6. ŠTRUKTÚRA PROJEKTU
- main.py     – hlavný skript s logikou výpočtov, GUI a vykreslením grafu
- README.txt  – dokumentácia a návod na spustenie

7. POZNÁMKY
- Hodnoty v poli sa generujú náhodne pri každom spustení programu, preto
  sa štatistiky a priebeh kriviek v grafe pri ďalšom spustení zmenia.
