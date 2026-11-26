import random
import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


def vzorec(x: float) -> float:
    """Uprav si podľa vlastného vzorca (napr. z Mendixu)."""
    return 2.5 * x + 10.0


class Aplikacia:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Zadanie 2 - Smart technológie vo výrobe")
        self.root.geometry("820x620")

        # 1. Pole aspoň 50 náhodných hodnôt (napr. teplota v °C)
        self.povodne_hodnoty = [round(random.uniform(15.0, 85.0), 2) for _ in range(60)]

        # 2. Práca s poľom hodnôt (minimálne 2 operácie: zoradenie + priemer, min, max)
        self.zoradene_hodnoty = sorted(self.povodne_hodnoty)
        self.priemer = round(sum(self.zoradene_hodnoty) / len(self.zoradene_hodnoty), 2)
        self.minimum = min(self.zoradene_hodnoty)
        self.maximum = max(self.zoradene_hodnoty)

        # 3. Výpočet podľa vzorca nad zoradenými hodnotami
        self.vypocitane_hodnoty = [round(vzorec(x), 2) for x in self.zoradene_hodnoty]

        self._vytvor_gui()
        self._vykresli_graf()

    def _vytvor_gui(self):
        # Horný panel: štatistiky (2+ operácie nad poľom)
        info_frame = tk.Frame(self.root, padx=10, pady=8)
        info_frame.pack(fill=tk.X)

        stats_text = (
            f"Počet prvkov: {len(self.zoradene_hodnoty)} | "
            f"Min: {self.minimum} | Max: {self.maximum} | Priemer: {self.priemer}"
        )
        tk.Label(info_frame, text=stats_text, font=("Arial", 10, "bold")).pack(anchor="w")

        # Stredný panel: vstup pre ľubovoľné číslo, tlačidlo a label s výsledkom
        calc_frame = tk.LabelFrame(self.root, text="Výpočet vzorca pre ľubovoľné číslo", padx=10, pady=8)
        calc_frame.pack(fill=tk.X, padx=10, pady=5)

        tk.Label(calc_frame, text="Zadaj číslo (x):").pack(side=tk.LEFT, padx=(0, 6))

        self.entry_cislo = tk.Entry(calc_frame, width=15)
        self.entry_cislo.pack(side=tk.LEFT, padx=(0, 8))
        self.entry_cislo.insert(0, "25")

        btn_vypocitaj = tk.Button(calc_frame, text="Vypočítaj", command=self.vypocitaj_pre_cislo)
        btn_vypocitaj.pack(side=tk.LEFT, padx=(0, 12))

        self.label_vysledok = tk.Label(calc_frame, text="Výsledok: -", font=("Arial", 10, "bold"))
        self.label_vysledok.pack(side=tk.LEFT)

        # Spodný panel: graf v GUI
        self.graf_frame = tk.Frame(self.root, padx=10, pady=5)
        self.graf_frame.pack(fill=tk.BOTH, expand=True)

    def vypocitaj_pre_cislo(self):
        surovy_text = self.entry_cislo.get().strip().replace(",", ".")
        try:
            x = float(surovy_text)
            y = round(vzorec(x), 2)
            self.label_vysledok.config(text=f"Výsledok pre x = {x}: {y}")
        except ValueError:
            messagebox.showerror("Chybný vstup", "Zadaj prosím platné číslo.")

    def _vykresli_graf(self):
        fig, ax = plt.subplots(figsize=(7.5, 4.2))
        indexy = list(range(1, len(self.zoradene_hodnoty) + 1))

        ax.plot(indexy, self.zoradene_hodnoty, label="Pôvodné hodnoty (zoradené)", marker="o", markersize=3)
        ax.plot(indexy, self.vypocitane_hodnoty, label="Vypočítané hodnoty (vzorec)", marker="x", markersize=3)

        ax.set_title("Porovnanie pôvodných a vypočítaných hodnôt")
        ax.set_xlabel("Index prvku")
        ax.set_ylabel("Hodnota")
        ax.legend()
        ax.grid(True, linestyle="--", alpha=0.5)

        canvas = FigureCanvasTkAgg(fig, master=self.graf_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)


if __name__ == "__main__":
    root = tk.Tk()
    app = Aplikacia(root)
    root.mainloop()