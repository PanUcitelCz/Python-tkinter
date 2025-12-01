"""
Autobazar - MVVM Demo Aplikace
==============================

Toto je hlavní vstupní bod aplikace.
Spouští se příkazem: python main.py

Aplikace demonstruje:
- Objektově orientované programování (OOP)
- Architektonický vzor MVVM (Model-View-ViewModel)
- Práci s knihovnou Tkinter pro GUI
- Persistenci dat pomocí JSON
"""

from view.main_window import MainWindow


def main():
    """
    Hlavní funkce aplikace.
    Vytvoří instanci hlavního okna a spustí aplikaci.
    """
    app = MainWindow()
    app.run()


if __name__ == "__main__":
    main()

