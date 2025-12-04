# 🚗 Autobazar - Výuková aplikace v Pythonu s Tkinter

## 📚 Úvod

Vítejte v tutoriálu pro vytvoření objektově orientované aplikace v Pythonu! Tato aplikace slouží jako praktický příklad pro pochopení:

- **Objektově orientovaného programování (OOP)**
- **Architektonického vzoru MVVM (Model-View-ViewModel)**
- **Práce s knihovnou Tkinter pro vytváření GUI**
- **Ukládání dat do JSON souboru**

---

## 🎯 Co budeme vytvářet?

Vytvoříme aplikaci pro správu autobazaru, která umožní:
- ✅ Zobrazit seznam automobilů v tabulce
- ✅ Přidat nový automobil
- ✅ Upravit existující automobil
- ✅ Smazat automobil
- ✅ Automaticky ukládat data do JSON souboru

---

## 🗺️ Plán vývoje - Krok za krokem s testováním v UI

> **DŮLEŽITÉ:** Nepíšeme celou aplikaci najednou! Po každém kroku **TESTUJEME přímo v aplikaci**, zda vše funguje správně. Studenti vidí, jak aplikace postupně roste.

### Přehled kroků

```
┌─────────────────────────────────────────────────────────────────┐
│              PLÁN VÝVOJE APLIKACE - UI FIRST                     │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  KROK 1: Prázdná tabulka                                        │
│     └── Vytvoříme UI s prázdnou tabulkou                        │
│     └── TEST: Spustíme aplikaci → vidíme prázdnou tabulku       │
│                                                                  │
│  KROK 2: Napojení JSON dat                                      │
│     └── Připravíme JSON soubor s daty                           │
│     └── Tabulka načte a zobrazí data z JSON                     │
│     └── TEST: Spustíme aplikaci → vidíme data v tabulce         │
│                                                                  │
│  KROK 3: Model Car + Přidávání aut                              │
│     └── Vytvoříme třídu Car                                     │
│     └── Přidáme formulář pro přidání auta                       │
│     └── TEST: Přidáme auto → objeví se v tabulce i v JSON       │
│                                                                  │
│  KROK 4: Editace a mazání                                       │
│     └── Přidáme možnost editovat auto                           │
│     └── Přidáme možnost smazat auto                             │
│     └── TEST: Upravíme/smažeme auto → změny se projeví          │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### Vizualizace růstu aplikace

```
┌─────────────────────────────────────────────────────────────────┐
│                JAK APLIKACE POSTUPNĚ ROSTE                       │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  KROK 1: Prázdná tabulka                                        │
│  ┌─────────────────────────────────────────┐                    │
│  │  🚗 Autobazar                      ─ □ X │                    │
│  ├─────────────────────────────────────────┤                    │
│  │  ID │ Značka │ Model │ Rok │ Cena │ ... │                    │
│  │─────┼────────┼───────┼─────┼──────┼─────│                    │
│  │     │        │       │     │      │     │  ← Prázdné!        │
│  │     │        │       │     │      │     │                    │
│  └─────────────────────────────────────────┘                    │
│                                                                  │
│  KROK 2: Data z JSON                                            │
│  ┌─────────────────────────────────────────┐                    │
│  │  🚗 Autobazar                      ─ □ X │                    │
│  ├─────────────────────────────────────────┤                    │
│  │  ID │ Značka │ Model   │ Rok  │ Cena    │                    │
│  │─────┼────────┼─────────┼──────┼─────────│                    │
│  │  0  │ Škoda  │ Octavia │ 2020 │ 450 000 │  ← Data z JSON!    │
│  │  1  │ BMW    │ X5      │ 2021 │ 720 000 │                    │
│  └─────────────────────────────────────────┘                    │
│                                                                  │
│  KROK 3: Tlačítko přidat                                        │
│  ┌─────────────────────────────────────────┐                    │
│  │  🚗 Autobazar                      ─ □ X │                    │
│  ├─────────────────────────────────────────┤                    │
│  │  [➕ Přidat auto]                        │  ← Nové tlačítko! │
│  │─────────────────────────────────────────│                    │
│  │  ID │ Značka │ Model   │ Rok  │ Cena    │                    │
│  │─────┼────────┼─────────┼──────┼─────────│                    │
│  │  0  │ Škoda  │ Octavia │ 2020 │ 450 000 │                    │
│  │  1  │ BMW    │ X5      │ 2021 │ 720 000 │                    │
│  │  2  │ Audi   │ A4      │ 2022 │ 890 000 │  ← Nově přidané!  │
│  └─────────────────────────────────────────┘                    │
│                                                                  │
│  KROK 4: Kompletní aplikace                                     │
│  ┌─────────────────────────────────────────┐                    │
│  │  🚗 Autobazar                      ─ □ X │                    │
│  ├─────────────────────────────────────────┤                    │
│  │  [➕ Přidat] [✏️ Upravit] [🗑️ Smazat]   │  ← Všechna tlač.! │
│  │─────────────────────────────────────────│                    │
│  │  ID │ Značka │ Model   │ Rok  │ Cena    │                    │
│  │─────┼────────┼─────────┼──────┼─────────│                    │
│  │  0  │ Škoda  │ Octavia │ 2020 │ 450 000 │                    │
│  │  1  │ BMW    │ X5      │ 2021 │ 720 000 │                    │
│  └─────────────────────────────────────────┘                    │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

---

## 📋 KROK 1: Vytvoření prázdné tabulky

**Cíl:** Zobrazit okno aplikace s prázdnou tabulkou

**Co vytvoříme:**
- `main.py` - vstupní bod
- `view/__init__.py` - inicializace balíčku
- `ui/car_table.py` - komponenta tabulky
- `view/main_window.py` - hlavní okno

### 1.1 Vytvoříme soubor `main.py`:

```python
from view.main_window import MainWindow


def main():
    app = MainWindow()
    app.run()


if __name__ == "__main__":
    main()
```

### 1.2 Vytvoříme složku `ui` a soubor `view/__init__.py`:

```python
# Zatím prázdný, později doplníme
```

### 1.3 Vytvoříme komponentu tabulky `ui/car_table.py`:

```python
import tkinter as tk
from tkinter import ttk


class CarTable(ttk.Frame):
    """
    Komponenta tabulky pro zobrazení automobilů.
    Zatím je prázdná - data přidáme v dalším kroku.
    """
    
    COLUMNS = ('id', 'brand', 'model', 'year', 'price', 'color', 'mileage')
    COLUMN_NAMES = {
        'id': 'ID',
        'brand': 'Značka',
        'model': 'Model',
        'year': 'Rok',
        'price': 'Cena (Kč)',
        'color': 'Barva',
        'mileage': 'Najeto (km)'
    }
    
    def __init__(self, parent):
        super().__init__(parent)
        self._create_widgets()
        self._configure_columns()
    
    def _create_widgets(self):
        """Vytvoří tabulku a scrollbar."""
        # Nastavení stylu
        style = ttk.Style()
        style.configure("Treeview", rowheight=30, font=('Segoe UI', 10))
        style.configure("Treeview.Heading", font=('Segoe UI', 10, 'bold'))
        
        # Vytvoření tabulky
        self.tree = ttk.Treeview(
            self,
            columns=self.COLUMNS,
            show='headings',
            selectmode='browse'
        )
        
        # Scrollbar
        self.scrollbar = ttk.Scrollbar(
            self,
            orient=tk.VERTICAL,
            command=self.tree.yview
        )
        self.tree.configure(yscrollcommand=self.scrollbar.set)
        
        # Rozmístění
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    def _configure_columns(self):
        """Nastaví hlavičky sloupců."""
        column_widths = {
            'id': 50, 'brand': 100, 'model': 100, 
            'year': 60, 'price': 100, 'color': 80, 'mileage': 100
        }
        
        for col in self.COLUMNS:
            self.tree.heading(col, text=self.COLUMN_NAMES[col])
            self.tree.column(col, width=column_widths.get(col, 100), anchor=tk.CENTER)
```

### 1.4 Vytvoříme hlavní okno `view/main_window.py`:

```python
import tkinter as tk
from tkinter import ttk
from ui.car_table import CarTable


class MainWindow:
    """
    Hlavní okno aplikace - KROK 1.
    Zobrazuje pouze prázdnou tabulku.
    """
    
    def __init__(self):
        self.root = tk.Tk()
        self._configure_window()
        self._create_widgets()
    
    def _configure_window(self):
        """Nastaví vlastnosti okna."""
        self.root.title("🚗 Autobazar - MVVM Demo")
        self.root.geometry("900x600")
        self.root.minsize(800, 500)
    
    def _create_widgets(self):
        """Vytvoří widgety okna."""
        # Hlavní kontejner
        main_frame = ttk.Frame(self.root, padding=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Nadpis
        title = ttk.Label(
            main_frame, 
            text="🚗 Autobazar Manager",
            font=('Segoe UI', 18, 'bold')
        )
        title.pack(pady=(0, 20))
        
        # Tabulka (zatím prázdná)
        table_frame = ttk.LabelFrame(main_frame, text="Seznam automobilů", padding=10)
        table_frame.pack(fill=tk.BOTH, expand=True)
        
        self.table = CarTable(table_frame)
        self.table.pack(fill=tk.BOTH, expand=True)
        
        # Informační text
        info = ttk.Label(
            main_frame,
            text="📝 Tabulka je zatím prázdná. V dalším kroku načteme data z JSON.",
            font=('Segoe UI', 10)
        )
        info.pack(pady=(10, 0))
    
    def run(self):
        """Spustí aplikaci."""
        self.root.mainloop()
```

### ✅ TEST KROKU 1 - Spusťte aplikaci:

```bash
python main.py
```

**Co byste měli vidět:**

```
┌─────────────────────────────────────────────────────────────────┐
│  🚗 Autobazar - MVVM Demo                                  ─ □ X │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│              🚗 Autobazar Manager                               │
│                                                                  │
│  ┌─ Seznam automobilů ────────────────────────────────────────┐ │
│  │                                                             │ │
│  │  ID │ Značka │ Model │ Rok │ Cena (Kč) │ Barva │ Najeto   │ │
│  │─────┼────────┼───────┼─────┼───────────┼───────┼──────────│ │
│  │     │        │       │     │           │       │          │ │
│  │                    (prázdná tabulka)                       │ │
│  │     │        │       │     │           │       │          │ │
│  │                                                             │ │
│  └─────────────────────────────────────────────────────────────┘ │
│                                                                  │
│  📝 Tabulka je zatím prázdná. V dalším kroku načteme data z JSON.│
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

**✅ Pokud vidíte prázdnou tabulku → KROK 1 je hotový! Pokračujeme na KROK 2.**

---

## 📋 KROK 2: Napojení JSON dat

**Cíl:** Tabulka zobrazí data načtená z JSON souboru

**Co vytvoříme/upravíme:**
- `data/cars.json` - soubor s testovacími daty
- `ui/car_table.py` - přidáme metodu `refresh()`
- `view/main_window.py` - načteme data a zobrazíme v tabulce

### 2.1 Vytvoříme složku `data` a soubor `data/cars.json`:

```json
[
    {
        "id": 0,
        "brand": "Škoda",
        "model": "Octavia",
        "year": 2020,
        "price": 450000,
        "color": "Bílá",
        "mileage": 45000
    },
    {
        "id": 1,
        "brand": "Volkswagen",
        "model": "Golf",
        "year": 2019,
        "price": 380000,
        "color": "Černá",
        "mileage": 62000
    },
    {
        "id": 2,
        "brand": "BMW",
        "model": "320d",
        "year": 2021,
        "price": 720000,
        "color": "Modrá",
        "mileage": 28000
    }
]
```

### 2.2 Upravíme `ui/car_table.py` - přidáme metodu pro načtení dat:

```python
import tkinter as tk
from tkinter import ttk


class CarTable(ttk.Frame):
    """
    Komponenta tabulky pro zobrazení automobilů.
    KROK 2: Přidána metoda refresh() pro zobrazení dat.
    """
    
    COLUMNS = ('id', 'brand', 'model', 'year', 'price', 'color', 'mileage')
    COLUMN_NAMES = {
        'id': 'ID',
        'brand': 'Značka',
        'model': 'Model',
        'year': 'Rok',
        'price': 'Cena (Kč)',
        'color': 'Barva',
        'mileage': 'Najeto (km)'
    }
    
    def __init__(self, parent):
        super().__init__(parent)
        self._create_widgets()
        self._configure_columns()
    
    def _create_widgets(self):
        """Vytvoří tabulku a scrollbar."""
        style = ttk.Style()
        style.configure("Treeview", rowheight=30, font=('Segoe UI', 10))
        style.configure("Treeview.Heading", font=('Segoe UI', 10, 'bold'))
        
        self.tree = ttk.Treeview(
            self,
            columns=self.COLUMNS,
            show='headings',
            selectmode='browse'
        )
        
        self.scrollbar = ttk.Scrollbar(
            self,
            orient=tk.VERTICAL,
            command=self.tree.yview
        )
        self.tree.configure(yscrollcommand=self.scrollbar.set)
        
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    def _configure_columns(self):
        """Nastaví hlavičky sloupců."""
        column_widths = {
            'id': 50, 'brand': 100, 'model': 100, 
            'year': 60, 'price': 100, 'color': 80, 'mileage': 100
        }
        
        for col in self.COLUMNS:
            self.tree.heading(col, text=self.COLUMN_NAMES[col])
            self.tree.column(col, width=column_widths.get(col, 100), anchor=tk.CENTER)
    
    # NOVÁ METODA - KROK 2
    def refresh(self, cars_data: list):
        """
        Obnoví data v tabulce.
        
        Args:
            cars_data: Seznam slovníků s daty automobilů
        """
        # Smažeme existující řádky
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Vložíme nová data
        for car in cars_data:
            values = (
                car['id'],
                car['brand'],
                car['model'],
                car['year'],
                f"{car['price']:,.0f}".replace(',', ' '),
                car['color'],
                f"{car['mileage']:,}".replace(',', ' ')
            )
            self.tree.insert('', tk.END, values=values)
```

### 2.3 Upravíme `view/main_window.py` - načteme data z JSON:

```python
import tkinter as tk
from tkinter import ttk
import json
from ui.car_table import CarTable


class MainWindow:
    """
    Hlavní okno aplikace - KROK 2.
    Načítá a zobrazuje data z JSON souboru.
    """
    
    def __init__(self):
        self.root = tk.Tk()
        self._configure_window()
        self._create_widgets()
        self._load_data()  # NOVÉ - načteme data
    
    def _configure_window(self):
        """Nastaví vlastnosti okna."""
        self.root.title("🚗 Autobazar - MVVM Demo")
        self.root.geometry("900x600")
        self.root.minsize(800, 500)
    
    def _create_widgets(self):
        """Vytvoří widgety okna."""
        main_frame = ttk.Frame(self.root, padding=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Nadpis se statistikou
        header_frame = ttk.Frame(main_frame)
        header_frame.pack(fill=tk.X, pady=(0, 20))
        
        title = ttk.Label(
            header_frame, 
            text="🚗 Autobazar Manager",
            font=('Segoe UI', 18, 'bold')
        )
        title.pack(side=tk.LEFT)
        
        self.stats_label = ttk.Label(
            header_frame,
            text="",
            font=('Segoe UI', 11)
        )
        self.stats_label.pack(side=tk.RIGHT)
        
        # Tabulka
        table_frame = ttk.LabelFrame(main_frame, text="Seznam automobilů", padding=10)
        table_frame.pack(fill=tk.BOTH, expand=True)
        
        self.table = CarTable(table_frame)
        self.table.pack(fill=tk.BOTH, expand=True)
    
    # NOVÁ METODA - KROK 2
    def _load_data(self):
        """Načte data z JSON souboru a zobrazí v tabulce."""
        try:
            with open('data/cars.json', 'r', encoding='utf-8') as file:
                cars_data = json.load(file)
            
            # Zobrazíme data v tabulce
            self.table.refresh(cars_data)
            
            # Aktualizujeme statistiku
            total_value = sum(car['price'] for car in cars_data)
            self.stats_label.configure(
                text=f"Počet vozidel: {len(cars_data)} | Celková hodnota: {total_value:,.0f} Kč".replace(',', ' ')
            )
        except FileNotFoundError:
            self.stats_label.configure(text="⚠️ Soubor data/cars.json nenalezen!")
    
    def run(self):
        """Spustí aplikaci."""
        self.root.mainloop()
```

### ✅ TEST KROKU 2 - Spusťte aplikaci:

```bash
python main.py
```

**Co byste měli vidět:**

```
┌─────────────────────────────────────────────────────────────────┐
│  🚗 Autobazar - MVVM Demo                                  ─ □ X │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  🚗 Autobazar Manager     Počet vozidel: 3 | Celková hodnota: ...│
│                                                                  │
│  ┌─ Seznam automobilů ────────────────────────────────────────┐ │
│  │                                                             │ │
│  │  ID │ Značka     │ Model   │ Rok  │ Cena (Kč) │ Barva │ km │ │
│  │─────┼────────────┼─────────┼──────┼───────────┼───────┼────│ │
│  │  0  │ Škoda      │ Octavia │ 2020 │ 450 000   │ Bílá  │ 45k│ │
│  │  1  │ Volkswagen │ Golf    │ 2019 │ 380 000   │ Černá │ 62k│ │
│  │  2  │ BMW        │ 320d    │ 2021 │ 720 000   │ Modrá │ 28k│ │
│  │                                                             │ │
│  └─────────────────────────────────────────────────────────────┘ │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

**✅ Pokud vidíte data z JSON v tabulce → KROK 2 je hotový! Pokračujeme na KROK 3.**

---

## 📋 KROK 3: Model Car + Přidávání automobilů

**Cíl:** Vytvořit třídu Car a možnost přidávat nová auta přes formulář

**Co vytvoříme/upravíme:**
- `models/__init__.py` - inicializace balíčku
- `models/car.py` - třída Car
- `data/__init__.py` - inicializace balíčku
- `data/json_service.py` - služba pro práci s JSON
- `ui/car_form.py` - formulář pro přidání auta
- `view/main_window.py` - přidáme tlačítko "Přidat"

### 3.1 Vytvoříme model `models/car.py`:

```python
class Car:
    """
    Třída reprezentující automobil.
    Každá instance = jeden automobil v autobazaru.
    """
    
    _id_counter = 0
    
    def __init__(self, brand: str, model: str, year: int, price: float, 
                 color: str, mileage: int, car_id: int = None):
        if car_id is not None:
            self.id = car_id
            if car_id >= Car._id_counter:
                Car._id_counter = car_id + 1
        else:
            self.id = Car._id_counter
            Car._id_counter += 1
        
        self.brand = brand
        self.model = model
        self.year = year
        self.price = price
        self.color = color
        self.mileage = mileage
    
    def to_dict(self) -> dict:
        """Převede auto na slovník pro uložení do JSON."""
        return {
            'id': self.id,
            'brand': self.brand,
            'model': self.model,
            'year': self.year,
            'price': self.price,
            'color': self.color,
            'mileage': self.mileage
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Car':
        """Vytvoří auto ze slovníku (z JSON)."""
        return cls(
            brand=data['brand'],
            model=data['model'],
            year=data['year'],
            price=data['price'],
            color=data['color'],
            mileage=data['mileage'],
            car_id=data.get('id')
        )
    
    def __str__(self) -> str:
        return f"{self.brand} {self.model} ({self.year}) - {self.price:,.0f} Kč"
```

### 3.2 Vytvoříme `models/__init__.py`:

```python
from models.car import Car

__all__ = ['Car']
```

### 3.3 Vytvoříme službu `data/json_service.py`:

```python
import json
import os
from typing import List
from models.car import Car


class JsonDataService:
    """Služba pro ukládání/načítání dat z JSON."""
    
    def __init__(self, file_path: str = "data/cars.json"):
        self.file_path = file_path
    
    def get_all_cars(self) -> List[Car]:
        """Načte všechna auta z JSON."""
        try:
            with open(self.file_path, 'r', encoding='utf-8') as file:
                data = json.load(file)
                return [Car.from_dict(car_data) for car_data in data]
        except (FileNotFoundError, json.JSONDecodeError):
            return []
    
    def save_car(self, car: Car):
        """Uloží nové auto do JSON."""
        cars = self.get_all_cars()
        cars.append(car)
        self._save_all(cars)
    
    def _save_all(self, cars: List[Car]):
        """Uloží všechna auta do JSON."""
        data = [car.to_dict() for car in cars]
        with open(self.file_path, 'w', encoding='utf-8') as file:
            json.dump(data, file, indent=4, ensure_ascii=False)
```

### 3.4 Vytvoříme `data/__init__.py`:

```python
from data.json_service import JsonDataService

__all__ = ['JsonDataService']
```

### 3.5 Vytvoříme formulář `ui/car_form.py`:

```python
import tkinter as tk
from tkinter import ttk, messagebox


class CarFormDialog(tk.Toplevel):
    """Dialogové okno pro přidání automobilu."""
    
    def __init__(self, parent, on_save=None):
        super().__init__(parent)
        self.on_save = on_save
        self.result = None
        
        self.title("Přidat automobil")
        self.resizable(False, False)
        self._create_widgets()
        self._center_window()
        
        self.grab_set()
        self.focus_set()
    
    def _create_widgets(self):
        """Vytvoří formulář."""
        main_frame = ttk.Frame(self, padding=20)
        main_frame.pack()
        
        # Pole formuláře
        fields = [
            ('brand', 'Značka:'),
            ('model', 'Model:'),
            ('year', 'Rok výroby:'),
            ('price', 'Cena (Kč):'),
            ('color', 'Barva:'),
            ('mileage', 'Najeto (km):')
        ]
        
        self.entries = {}
        for i, (name, label) in enumerate(fields):
            ttk.Label(main_frame, text=label).grid(row=i, column=0, sticky=tk.W, pady=5)
            entry = ttk.Entry(main_frame, width=30)
            entry.grid(row=i, column=1, pady=5, padx=(10, 0))
            self.entries[name] = entry
        
        # Tlačítka
        btn_frame = ttk.Frame(main_frame)
        btn_frame.grid(row=len(fields), column=0, columnspan=2, pady=(20, 0))
        
        ttk.Button(btn_frame, text="Uložit", command=self._on_save).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Zrušit", command=self.destroy).pack(side=tk.LEFT, padx=5)
    
    def _on_save(self):
        """Validuje a uloží data."""
        try:
            data = {
                'brand': self.entries['brand'].get().strip(),
                'model': self.entries['model'].get().strip(),
                'year': int(self.entries['year'].get()),
                'price': float(self.entries['price'].get()),
                'color': self.entries['color'].get().strip(),
                'mileage': int(self.entries['mileage'].get())
            }
            
            if not all([data['brand'], data['model'], data['color']]):
                raise ValueError("Vyplňte všechna pole!")
            
            self.result = data
            if self.on_save:
                self.on_save(data)
            self.destroy()
            
        except ValueError as e:
            messagebox.showerror("Chyba", str(e), parent=self)
    
    def _center_window(self):
        """Vycentruje okno."""
        self.update_idletasks()
        x = (self.winfo_screenwidth() // 2) - (self.winfo_width() // 2)
        y = (self.winfo_screenheight() // 2) - (self.winfo_height() // 2)
        self.geometry(f'+{x}+{y}')
```

### 3.6 Upravíme `view/main_window.py` - přidáme tlačítko:

```python
import tkinter as tk
from tkinter import ttk
from ui.car_table import CarTable
from ui.car_form import CarFormDialog
from data.json_service import JsonDataService
from models.car import Car


class MainWindow:
    """
    Hlavní okno aplikace - KROK 3.
    Přidána možnost přidávat nová auta.
    """
    
    def __init__(self):
        self.root = tk.Tk()
        self.data_service = JsonDataService()
        self._configure_window()
        self._create_widgets()
        self._refresh_data()
    
    def _configure_window(self):
        self.root.title("🚗 Autobazar - MVVM Demo")
        self.root.geometry("900x600")
        self.root.minsize(800, 500)
    
    def _create_widgets(self):
        main_frame = ttk.Frame(self.root, padding=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Header
        header_frame = ttk.Frame(main_frame)
        header_frame.pack(fill=tk.X, pady=(0, 15))
        
        title = ttk.Label(header_frame, text="🚗 Autobazar Manager", font=('Segoe UI', 18, 'bold'))
        title.pack(side=tk.LEFT)
        
        self.stats_label = ttk.Label(header_frame, text="", font=('Segoe UI', 11))
        self.stats_label.pack(side=tk.RIGHT)
        
        # NOVÉ - Toolbar s tlačítkem
        toolbar = ttk.Frame(main_frame)
        toolbar.pack(fill=tk.X, pady=(0, 10))
        
        self.add_btn = ttk.Button(
            toolbar,
            text="➕ Přidat auto",
            command=self._on_add_car
        )
        self.add_btn.pack(side=tk.LEFT)
        
        # Tabulka
        table_frame = ttk.LabelFrame(main_frame, text="Seznam automobilů", padding=10)
        table_frame.pack(fill=tk.BOTH, expand=True)
        
        self.table = CarTable(table_frame)
        self.table.pack(fill=tk.BOTH, expand=True)
    
    def _refresh_data(self):
        """Načte data a aktualizuje tabulku."""
        cars = self.data_service.get_all_cars()
        
        # Připravíme data pro tabulku
        cars_data = [car.to_dict() for car in cars]
        self.table.refresh(cars_data)
        
        # Statistika
        total_value = sum(car.price for car in cars)
        self.stats_label.configure(
            text=f"Počet vozidel: {len(cars)} | Celková hodnota: {total_value:,.0f} Kč".replace(',', ' ')
        )
    
    # NOVÁ METODA - KROK 3
    def _on_add_car(self):
        """Handler pro tlačítko Přidat."""
        def on_save(data):
            # Vytvoříme nové auto
            new_car = Car(
                brand=data['brand'],
                model=data['model'],
                year=data['year'],
                price=data['price'],
                color=data['color'],
                mileage=data['mileage']
            )
            # Uložíme do JSON
            self.data_service.save_car(new_car)
            # Aktualizujeme tabulku
            self._refresh_data()
        
        CarFormDialog(self.root, on_save=on_save)
    
    def run(self):
        self.root.mainloop()
```

### ✅ TEST KROKU 3 - Spusťte aplikaci a přidejte auto:

```bash
python main.py
```

**Testovací postup:**

1. **Klikněte na "➕ Přidat auto"**
2. **Vyplňte formulář:**
   - Značka: Audi
   - Model: A4
   - Rok: 2022
   - Cena: 890000
   - Barva: Šedá
   - Najeto: 15000
3. **Klikněte "Uložit"**
4. **Zkontrolujte:**
   - Nové auto se objevilo v tabulce
   - Počet vozidel se zvýšil
   - Celková hodnota se aktualizovala

```
┌─────────────────────────────────────────────────────────────────┐
│  🚗 Autobazar - MVVM Demo                                  ─ □ X │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  🚗 Autobazar Manager     Počet vozidel: 4 | Celková hodnota: ...│
│                                                                  │
│  [➕ Přidat auto]                                                │
│                                                                  │
│  ┌─ Seznam automobilů ────────────────────────────────────────┐ │
│  │  ID │ Značka     │ Model   │ Rok  │ Cena (Kč) │ Barva     │ │
│  │─────┼────────────┼─────────┼──────┼───────────┼───────────│ │
│  │  0  │ Škoda      │ Octavia │ 2020 │ 450 000   │ Bílá      │ │
│  │  1  │ Volkswagen │ Golf    │ 2019 │ 380 000   │ Černá     │ │
│  │  2  │ BMW        │ 320d    │ 2021 │ 720 000   │ Modrá     │ │
│  │  3  │ Audi       │ A4      │ 2022 │ 890 000   │ Šedá      │ │ ← NOVÉ!
│  └─────────────────────────────────────────────────────────────┘ │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

**Ověření v JSON:** Otevřete `data/cars.json` - měli byste vidět nové auto.

**✅ Pokud můžete přidat auto a vidíte ho v tabulce → KROK 3 je hotový!**

---

## 📋 KROK 4: Editace a mazání automobilů

**Cíl:** Přidat možnost upravit a smazat existující automobily

(Tento krok doplníte jako domácí úkol nebo v další lekci)

**Co přidáme:**
- Tlačítko "✏️ Upravit" - otevře formulář s daty vybraného auta
- Tlačítko "🗑️ Smazat" - smaže vybrané auto po potvrzení
- Výběr řádku v tabulce

---

## 📊 Shrnutí vývoje aplikace

```
┌─────────────────────────────────────────────────────────────────┐
│                    POSTUP VÝVOJE - UI FIRST                      │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  KROK 1                          KROK 2                         │
│  ┌────────────────┐              ┌────────────────┐             │
│  │ Prázdná        │              │ Data z JSON    │             │
│  │ tabulka        │─────────────►│ v tabulce      │             │
│  │                │              │                │             │
│  └────────────────┘              └────────────────┘             │
│         │                               │                       │
│         ▼                               ▼                       │
│  ┌─────────────┐                 ┌─────────────┐               │
│  │ TEST: Vidím │                 │ TEST: Vidím │               │
│  │ prázdnou    │                 │ 3 auta      │               │
│  │ tabulku? ✓  │                 │ v tabulce? ✓│               │
│  └─────────────┘                 └─────────────┘               │
│                                                                  │
│  KROK 3                          KROK 4                         │
│  ┌────────────────┐              ┌────────────────┐             │
│  │ Tlačítko       │              │ Editace +      │             │
│  │ Přidat auto    │─────────────►│ Mazání         │             │
│  │                │              │                │             │
│  └────────────────┘              └────────────────┘             │
│         │                               │                       │
│         ▼                               ▼                       │
│  ┌─────────────┐                 ┌─────────────┐               │
│  │ TEST: Přidám│                 │ TEST: Můžu  │               │
│  │ auto a vidím│                 │ upravit a   │               │
│  │ ho? ✓       │                 │ smazat? ✓   │               │
│  └─────────────┘                 └─────────────┘               │
│                                                                  │
│                        ┌─────────────┐                          │
│                        │   HOTOVO    │                          │
│                        │     🎉      │                          │
│                        └─────────────┘                          │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

---

## 🎨 Přehled použitých Tkinter funkcí a widgetů

V této aplikaci používáme knihovnu **Tkinter** - standardní knihovnu Pythonu pro tvorbu grafického rozhraní (GUI). Zde je přehled všech použitých komponent:

### Základní moduly

```python
import tkinter as tk      # Hlavní modul Tkinter
from tkinter import ttk   # Themed widgets (moderní vzhled)
from tkinter import messagebox  # Dialogová okna pro zprávy
```

### Použité widgety (komponenty)

| Widget | Popis | Kde používáme |
|--------|-------|---------------|
| `tk.Tk()` | Hlavní okno aplikace | `MainWindow` |
| `tk.Toplevel()` | Nové (dialogové) okno | `CarFormDialog` |
| `ttk.Frame` | Kontejner pro seskupení widgetů | Všude |
| `ttk.Label` | Textový popisek | Formulář, hlavička |
| `ttk.Entry` | Jednořádkové textové pole | Formulář |
| `ttk.Button` | Tlačítko | Toolbar, formulář |
| `ttk.Treeview` | Tabulka/seznam | `CarTable` |
| `ttk.Scrollbar` | Posuvník | `CarTable` |
| `ttk.LabelFrame` | Frame s popiskem | Seznam automobilů |
| `ttk.Separator` | Oddělovací čára | Toolbar |
| `ttk.Style` | Nastavení stylů | Hlavní okno |

### Metody pro rozmístění widgetů

| Metoda | Popis | Příklad |
|--------|-------|---------|
| `pack()` | Umístí widget automaticky | `widget.pack(side=tk.LEFT, fill=tk.BOTH)` |
| `grid()` | Umístí widget do mřížky | `widget.grid(row=0, column=1)` |

### Metody pro práci s okny

| Metoda | Popis |
|--------|-------|
| `title()` | Nastaví titulek okna |
| `geometry()` | Nastaví velikost a pozici okna |
| `minsize()` | Nastaví minimální velikost |
| `resizable()` | Povolí/zakáže změnu velikosti |
| `configure()` | Nastaví vlastnosti widgetu |
| `mainloop()` | Spustí smyčku událostí |
| `destroy()` | Zavře okno |
| `grab_set()` | Udělá okno modální |
| `focus_set()` | Nastaví fokus na widget |

### Metody pro práci s událostmi

| Metoda | Popis | Příklad |
|--------|-------|---------|
| `bind()` | Naváže událost na funkci | `widget.bind('<Return>', handler)` |
| `command=` | Callback pro tlačítko | `Button(command=self.on_click)` |

### Dialogová okna (messagebox)

```python
messagebox.showerror("Chyba", "Popis chyby")     # Chybová zpráva
messagebox.askyesno("Otázka", "Text otázky")     # Ano/Ne dialog
```

### Vizualizace hierarchie widgetů

```
┌─────────────────────────────────────────────────────────────────┐
│                    HIERARCHIE WIDGETŮ                            │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  tk.Tk (MainWindow)                                             │
│    │                                                             │
│    ├── ttk.Frame (main_container)                               │
│    │     │                                                       │
│    │     ├── ttk.Frame (header_frame)                           │
│    │     │     ├── ttk.Label (title)                            │
│    │     │     └── ttk.Label (stats)                            │
│    │     │                                                       │
│    │     ├── ttk.Frame (toolbar_frame)                          │
│    │     │     ├── ttk.Button (přidat)                          │
│    │     │     ├── ttk.Button (upravit)                         │
│    │     │     ├── ttk.Button (smazat)                          │
│    │     │     └── ttk.Button (obnovit)                         │
│    │     │                                                       │
│    │     ├── ttk.LabelFrame (table_frame)                       │
│    │     │     └── CarTable (ttk.Frame)                         │
│    │     │           ├── ttk.Treeview                           │
│    │     │           └── ttk.Scrollbar                          │
│    │     │                                                       │
│    │     └── ttk.Frame (status_frame)                           │
│    │           └── ttk.Label (status)                           │
│    │                                                             │
│    └── tk.Toplevel (CarFormDialog) ← otevře se při akci        │
│          └── ttk.Frame                                          │
│                ├── ttk.Label + ttk.Entry (formulář)            │
│                └── ttk.Button (uložit, zrušit)                  │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

---

## 📦 Co je `__init__.py` a proč ho vytváříme?

### Vysvětlení

Soubor `__init__.py` je speciální soubor v Pythonu, který označuje složku jako **balíček (package)**. Díky němu můžeme importovat moduly ze složky.

```
┌─────────────────────────────────────────────────────────────────┐
│                    CO JE __init__.py?                            │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  BEZ __init__.py:                                               │
│  ─────────────────                                              │
│  models/                                                         │
│    └── car.py                                                   │
│                                                                  │
│  from models.car import Car  ← NEFUNGUJE!                       │
│  Python neví, že "models" je balíček                            │
│                                                                  │
│  ─────────────────────────────────────────────────────────────  │
│                                                                  │
│  S __init__.py:                                                 │
│  ─────────────────                                              │
│  models/                                                         │
│    ├── __init__.py  ← Označuje složku jako balíček             │
│    └── car.py                                                   │
│                                                                  │
│  from models.car import Car  ← FUNGUJE!                         │
│  from models import Car      ← FUNGUJE! (díky __init__.py)     │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### Co obsahuje náš `__init__.py`?

```python
# models/__init__.py
from models.car import Car

__all__ = ['Car']
```

**Vysvětlení:**
1. `from models.car import Car` - importuje třídu Car z car.py
2. `__all__ = ['Car']` - definuje, co se exportuje při `from models import *`

### Proč je to užitečné?

```python
# BEZ správného __init__.py musíme psát:
from models.car import Car

# S __init__.py můžeme psát zkráceně:
from models import Car
```

### Přehled všech `__init__.py` v projektu

| Soubor | Obsah | Účel |
|--------|-------|------|
| `models/__init__.py` | `from models.car import Car` | Export třídy Car |
| `viewmodels/__init__.py` | `from viewmodels.car_viewmodel import CarViewModel` | Export ViewModelu |
| `view/__init__.py` | `from ui.car_table import CarTable` atd. | Export UI komponent |
| `data/__init__.py` | `from data.json_service import JsonDataService` | Export datové služby |

### Vizualizace importů

```
┌─────────────────────────────────────────────────────────────────┐
│                    JAK FUNGUJÍ IMPORTY                           │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  main.py                                                         │
│    │                                                             │
│    │  from ui.main_window import MainWindow                     │
│    │                                                             │
│    └──► view/__init__.py                                          │
│           │                                                      │
│           │  from ui.main_window import MainWindow              │
│           │                                                      │
│           └──► view/main_window.py                                │
│                  │                                               │
│                  │  from viewmodels import CarViewModel         │
│                  │                                               │
│                  └──► viewmodels/__init__.py                    │
│                         │                                        │
│                         └──► viewmodels/car_viewmodel.py        │
│                                │                                 │
│                                │  from models import Car        │
│                                │                                 │
│                                └──► models/__init__.py          │
│                                       │                          │
│                                       └──► models/car.py        │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

---

## 📁 Struktura projektu

### Jak projekt roste v jednotlivých krocích:

```
┌─────────────────────────────────────────────────────────────────┐
│  KROK 1: Prázdná tabulka                                        │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  Python-tkinter/                                                │
│  │                                                               │
│  ├── main.py              ← Vstupní bod                         │
│  ├── view/                ← VIEW (samostatná okna)              │
│  │   ├── __init__.py                                            │
│  │   └── main_window.py   ← Hlavní okno                         │
│  │                                                               │
│  └── ui/                  ← KOMPONENTY (znovupoužitelné)        │
│      ├── __init__.py                                            │
│      └── car_table.py     ← Komponenta tabulky                  │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│  KROK 2: + JSON data                                            │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  Python-tkinter/                                                │
│  │                                                               │
│  ├── main.py                                                    │
│  ├── view/                                                      │
│  │   ├── __init__.py                                            │
│  │   └── main_window.py   ← Načítá JSON                         │
│  │                                                               │
│  ├── ui/                                                        │
│  │   ├── __init__.py                                            │
│  │   └── car_table.py     ← Přidána metoda refresh()            │
│  │                                                               │
│  └── data/                ← NOVÁ SLOŽKA                         │
│      └── cars.json        ← Testovací data                      │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│  KROK 3: + Model Car + Přidávání                                │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  Python-tkinter/                                                │
│  │                                                               │
│  ├── main.py                                                    │
│  │                                                               │
│  ├── models/              ← NOVÁ SLOŽKA                         │
│  │   ├── __init__.py                                            │
│  │   └── car.py           ← Třída Car                           │
│  │                                                               │
│  ├── view/                                                      │
│  │   ├── __init__.py                                            │
│  │   └── main_window.py   ← Přidáno tlačítko "Přidat"           │
│  │                                                               │
│  ├── ui/                                                        │
│  │   ├── __init__.py                                            │
│  │   ├── car_table.py                                           │
│  │   └── car_form.py      ← NOVÝ - formulář                     │
│  │                                                               │
│  └── data/                                                      │
│      ├── __init__.py      ← NOVÝ                                │
│      ├── json_service.py  ← NOVÝ - služba pro JSON              │
│      └── cars.json                                              │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│  KROK 4: + Editace + Mazání + ViewModel (finální verze)         │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  Python-tkinter/                                                │
│  │                                                               │
│  ├── main.py                                                    │
│  │                                                               │
│  ├── models/              ← MODEL                               │
│  │   ├── __init__.py                                            │
│  │   └── car.py                                                 │
│  │                                                               │
│  ├── viewmodels/          ← VIEWMODEL (nová složka)             │
│  │   ├── __init__.py                                            │
│  │   └── car_viewmodel.py ← Logika aplikace                     │
│  │                                                               │
│  ├── view/                ← VIEW (okna)                         │
│  │   ├── __init__.py                                            │
│  │   └── main_window.py   ← + Upravit, Smazat                   │
│  │                                                               │
│  ├── ui/                  ← UI KOMPONENTY                       │
│  │   ├── __init__.py                                            │
│  │   ├── car_table.py     ← + výběr řádku                       │
│  │   └── car_form.py      ← + editace                           │
│  │                                                               │
│  └── data/                ← DATOVÁ VRSTVA                       │
│      ├── __init__.py                                            │
│      ├── json_service.py                                        │
│      └── cars.json                                              │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### Finální struktura projektu:

```
Python-tkinter/
│
├── main.py                 # Vstupní bod aplikace
│
├── models/                 # MODEL - Datové modely
│   ├── __init__.py
│   └── car.py             # Třída Car
│
├── viewmodels/            # VIEWMODEL - Logika aplikace
│   ├── __init__.py
│   └── car_viewmodel.py   # ViewModel pro automobily
│
├── view/                  # VIEW - Samostatná okna
│   ├── __init__.py
│   └── main_window.py     # Hlavní okno aplikace
│
├── ui/                    # UI KOMPONENTY - Znovupoužitelné prvky
│   ├── __init__.py
│   ├── car_table.py       # Komponenta tabulky
│   └── car_form.py        # Dialogové okno formuláře
│
├── data/                  # DATOVÁ VRSTVA
│   ├── __init__.py
│   ├── json_service.py    # Služba pro práci s JSON
│   └── cars.json          # Soubor s daty
│
└── README.md              # Tento soubor
```

---

## 🏗️ Co je MVVM?

**MVVM (Model-View-ViewModel)** je architektonický vzor, který odděluje různé části aplikace:

```
┌─────────────────────────────────────────────────────────────────┐
│                         MVVM ARCHITEKTURA                        │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│    ┌──────────┐      ┌──────────────┐      ┌──────────┐         │
│    │  MODEL   │◄────►│  VIEWMODEL   │◄────►│   VIEW   │         │
│    └──────────┘      └──────────────┘      └──────────┘         │
│         │                   │                    │              │
│         ▼                   ▼                    ▼              │
│    ┌──────────┐      ┌──────────────┐      ┌──────────┐         │
│    │  Data    │      │   Logika     │      │    UI    │         │
│    │  (Car)   │      │  aplikace    │      │ (Tkinter)│         │
│    └──────────┘      └──────────────┘      └──────────┘         │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### Vysvětlení jednotlivých částí:

| Komponenta | Popis | V naší aplikaci |
|------------|-------|-----------------|
| **Model** | Reprezentuje data a jejich strukturu | `Car` třída |
| **View** | Zobrazuje data uživateli (UI) | `MainWindow`, `CarTable`, `CarFormDialog` |
| **ViewModel** | Obsahuje logiku a propojuje Model s View | `CarViewModel` |

### Proč používat MVVM?

1. **Oddělení zodpovědností** - každá část má jasný účel
2. **Testovatelnost** - můžeme testovat logiku bez UI
3. **Udržovatelnost** - změny v jedné části neovlivní ostatní
4. **Znovupoužitelnost** - komponenty lze použít jinde

---

## 📖 Krok za krokem

### KROK 1: Vytvoření struktury složek

Nejprve vytvoříme adresářovou strukturu:

```
models/
view/
viewmodels/
data/
```

---

### KROK 2: Vytvoření modelu (Car)

**Účel:** Model reprezentuje data v naší aplikaci. Třída `Car` definuje, jaké vlastnosti má automobil.

#### Kód BEZ komentářů:

```python
class Car:
    
    _id_counter = 0
    
    def __init__(self, brand: str, model: str, year: int, price: float, 
                 color: str, mileage: int, car_id: int = None):
        if car_id is not None:
            self.id = car_id
            if car_id >= Car._id_counter:
                Car._id_counter = car_id + 1
        else:
            self.id = Car._id_counter
            Car._id_counter += 1
        
        self.brand = brand
        self.model = model
        self.year = year
        self.price = price
        self.color = color
        self.mileage = mileage
    
    def to_dict(self) -> dict:
        return {
            'id': self.id,
            'brand': self.brand,
            'model': self.model,
            'year': self.year,
            'price': self.price,
            'color': self.color,
            'mileage': self.mileage
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Car':
        return cls(
            brand=data['brand'],
            model=data['model'],
            year=data['year'],
            price=data['price'],
            color=data['color'],
            mileage=data['mileage'],
            car_id=data.get('id')
        )
    
    def update(self, brand: str = None, model: str = None, year: int = None,
               price: float = None, color: str = None, mileage: int = None):
        if brand is not None:
            self.brand = brand
        if model is not None:
            self.model = model
        if year is not None:
            self.year = year
        if price is not None:
            self.price = price
        if color is not None:
            self.color = color
        if mileage is not None:
            self.mileage = mileage
    
    def __str__(self) -> str:
        return f"{self.brand} {self.model} ({self.year}) - {self.price:,.0f} Kč"
    
    def __repr__(self) -> str:
        return f"Car(id={self.id}, brand='{self.brand}', model='{self.model}')"
```

#### Kód S komentáři:

```python
class Car:
    """
    Třída reprezentující automobil v autobazaru.
    
    Tato třída slouží jako datový model v architektuře MVVM.
    Každá instance představuje jeden automobil se všemi jeho vlastnostmi.
    """
    
    # Třídní proměnná pro generování unikátních ID
    # Sdílená mezi všemi instancemi třídy
    _id_counter = 0
    
    def __init__(self, brand: str, model: str, year: int, price: float, 
                 color: str, mileage: int, car_id: int = None):
        """
        Konstruktor - volá se při vytvoření nové instance.
        
        Parametry:
            brand: Značka automobilu (např. "Škoda")
            model: Model automobilu (např. "Octavia")
            year: Rok výroby
            price: Cena v Kč
            color: Barva automobilu
            mileage: Počet najetých kilometrů
            car_id: Volitelný ID (používá se při načítání z JSON)
        """
        # Pokud je poskytnuto ID (načítání z JSON), použijeme ho
        if car_id is not None:
            self.id = car_id
            # Zajistíme, že counter bude vždy vyšší než nejvyšší ID
            if car_id >= Car._id_counter:
                Car._id_counter = car_id + 1
        else:
            # Pro nové automobily generujeme automatické ID
            self.id = Car._id_counter
            Car._id_counter += 1
        
        # Uložení atributů instance
        self.brand = brand
        self.model = model
        self.year = year
        self.price = price
        self.color = color
        self.mileage = mileage
    
    def to_dict(self) -> dict:
        """
        Převede instanci na slovník.
        
        Slovník lze snadno uložit do JSON souboru.
        Toto je běžný pattern pro serializaci objektů.
        
        Vrací:
            dict: Slovník se všemi atributy automobilu
        """
        return {
            'id': self.id,
            'brand': self.brand,
            'model': self.model,
            'year': self.year,
            'price': self.price,
            'color': self.color,
            'mileage': self.mileage
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Car':
        """
        Vytvoří instanci ze slovníku (class method).
        
        @classmethod znamená, že metoda patří třídě, ne instanci.
        Používá se pro alternativní konstruktory.
        'cls' odkazuje na třídu Car.
        
        Parametry:
            data: Slovník s daty automobilu
            
        Vrací:
            Car: Nová instance automobilu
        """
        return cls(
            brand=data['brand'],
            model=data['model'],
            year=data['year'],
            price=data['price'],
            color=data['color'],
            mileage=data['mileage'],
            car_id=data.get('id')  # .get() vrátí None pokud klíč neexistuje
        )
    
    def update(self, brand: str = None, model: str = None, year: int = None,
               price: float = None, color: str = None, mileage: int = None):
        """
        Aktualizuje atributy automobilu.
        
        Všechny parametry jsou volitelné (výchozí hodnota None).
        Aktualizují se pouze parametry, které nejsou None.
        """
        if brand is not None:
            self.brand = brand
        if model is not None:
            self.model = model
        if year is not None:
            self.year = year
        if price is not None:
            self.price = price
        if color is not None:
            self.color = color
        if mileage is not None:
            self.mileage = mileage
    
    def __str__(self) -> str:
        """
        Magická metoda pro textovou reprezentaci.
        Volá se při print(car) nebo str(car).
        """
        return f"{self.brand} {self.model} ({self.year}) - {self.price:,.0f} Kč"
    
    def __repr__(self) -> str:
        """
        Magická metoda pro debugging.
        Volá se při repr(car) nebo v interaktivním režimu.
        """
        return f"Car(id={self.id}, brand='{self.brand}', model='{self.model}')"
```

#### Co jsme se naučili:

```
┌────────────────────────────────────────────────────────────────┐
│                    KLÍČOVÉ KONCEPTY - MODEL                     │
├────────────────────────────────────────────────────────────────┤
│                                                                 │
│  1. TŘÍDA (class)                                              │
│     └── Šablona pro vytváření objektů                          │
│                                                                 │
│  2. KONSTRUKTOR (__init__)                                     │
│     └── Speciální metoda volaná při vytvoření instance         │
│                                                                 │
│  3. ATRIBUTY INSTANCE (self.něco)                              │
│     └── Data patřící konkrétní instanci                        │
│                                                                 │
│  4. TŘÍDNÍ PROMĚNNÁ (_id_counter)                              │
│     └── Data sdílená mezi všemi instancemi                     │
│                                                                 │
│  5. METODY INSTANCE (to_dict, update)                          │
│     └── Funkce pracující s daty instance                       │
│                                                                 │
│  6. CLASS METHOD (@classmethod)                                │
│     └── Metoda patřící třídě, ne instanci                      │
│                                                                 │
│  7. MAGICKÉ METODY (__str__, __repr__)                         │
│     └── Speciální metody pro Python operace                    │
│                                                                 │
└────────────────────────────────────────────────────────────────┘
```

---

### KROK 3: Vytvoření datové služby (JsonDataService)

**Účel:** Tato třída zajišťuje ukládání a načítání dat z JSON souboru. Funguje jako jednoduchá náhrada databáze.

#### Co je JSON?

JSON (JavaScript Object Notation) je textový formát pro ukládání dat:

```json
[
    {
        "id": 0,
        "brand": "Škoda",
        "model": "Octavia",
        "year": 2020,
        "price": 450000,
        "color": "Bílá",
        "mileage": 45000
    },
    {
        "id": 1,
        "brand": "Volkswagen",
        "model": "Golf",
        "year": 2019,
        "price": 380000,
        "color": "Černá",
        "mileage": 62000
    }
]
```

#### Kód BEZ komentářů:

```python
import json
import os
from typing import List
from models.car import Car


class JsonDataService:
    
    def __init__(self, file_path: str = "data/cars.json"):
        self.file_path = file_path
        self._ensure_file_exists()
    
    def _ensure_file_exists(self):
        if not os.path.exists(self.file_path):
            directory = os.path.dirname(self.file_path)
            if directory and not os.path.exists(directory):
                os.makedirs(directory)
            self._save_to_file([])
    
    def _save_to_file(self, data: List[dict]):
        with open(self.file_path, 'w', encoding='utf-8') as file:
            json.dump(data, file, indent=4, ensure_ascii=False)
    
    def _load_from_file(self) -> List[dict]:
        try:
            with open(self.file_path, 'r', encoding='utf-8') as file:
                return json.load(file)
        except (json.JSONDecodeError, FileNotFoundError):
            return []
    
    def get_all_cars(self) -> List[Car]:
        data = self._load_from_file()
        cars = []
        for car_data in data:
            car = Car.from_dict(car_data)
            cars.append(car)
        return cars
    
    def save_car(self, car: Car):
        data = self._load_from_file()
        data.append(car.to_dict())
        self._save_to_file(data)
    
    def update_car(self, car: Car):
        data = self._load_from_file()
        for i, car_data in enumerate(data):
            if car_data['id'] == car.id:
                data[i] = car.to_dict()
                break
        self._save_to_file(data)
    
    def delete_car(self, car_id: int):
        data = self._load_from_file()
        data = [car_data for car_data in data if car_data['id'] != car_id]
        self._save_to_file(data)
```

#### Kód S komentáři:

```python
import json      # Modul pro práci s JSON formátem
import os        # Modul pro práci se souborovým systémem
from typing import List  # Pro typové anotace
from models.car import Car  # Importujeme náš model


class JsonDataService:
    """
    Služba pro práci s JSON souborem jako datovým úložištěm.
    
    Tato třída zajišťuje persistenci dat - ukládání a načítání
    automobilů do/z JSON souboru. Funguje jako jednoduchá náhrada
    databáze pro výukové účely.
    """
    
    def __init__(self, file_path: str = "data/cars.json"):
        """
        Konstruktor služby.
        
        Parametry:
            file_path: Cesta k JSON souboru (výchozí: data/cars.json)
        """
        self.file_path = file_path
        self._ensure_file_exists()  # Zajistíme, že soubor existuje
    
    def _ensure_file_exists(self):
        """
        Privátní metoda (začíná podtržítkem).
        Zajistí, že JSON soubor existuje.
        """
        # Kontrola, zda soubor existuje
        if not os.path.exists(self.file_path):
            # Získáme adresář ze cesty
            directory = os.path.dirname(self.file_path)
            # Vytvoříme adresář, pokud neexistuje
            if directory and not os.path.exists(directory):
                os.makedirs(directory)
            # Vytvoříme prázdný JSON soubor
            self._save_to_file([])
    
    def _save_to_file(self, data: List[dict]):
        """
        Uloží data do JSON souboru.
        
        Použití 'with' zajistí automatické zavření souboru.
        """
        # 'w' = write mode, encoding pro české znaky
        with open(self.file_path, 'w', encoding='utf-8') as file:
            # json.dump() zapíše Python data jako JSON
            # indent=4 = odsazení pro čitelnost
            # ensure_ascii=False = povolí české znaky
            json.dump(data, file, indent=4, ensure_ascii=False)
    
    def _load_from_file(self) -> List[dict]:
        """
        Načte data z JSON souboru.
        
        Vrací:
            List[dict]: Seznam slovníků s daty
        """
        try:
            with open(self.file_path, 'r', encoding='utf-8') as file:
                # json.load() načte JSON a převede na Python data
                return json.load(file)
        except (json.JSONDecodeError, FileNotFoundError):
            # Pokud je soubor poškozený nebo neexistuje
            return []
    
    def get_all_cars(self) -> List[Car]:
        """
        Načte všechny automobily z JSON.
        
        1. Načte surová data ze souboru
        2. Převede každý slovník na instanci Car
        
        Vrací:
            List[Car]: Seznam instancí Car
        """
        data = self._load_from_file()
        cars = []
        for car_data in data:
            # Použijeme class method from_dict pro vytvoření instance
            car = Car.from_dict(car_data)
            cars.append(car)
        return cars
    
    def save_car(self, car: Car):
        """
        Uloží nový automobil.
        
        1. Načte stávající data
        2. Přidá nový automobil
        3. Uloží zpět do souboru
        """
        data = self._load_from_file()
        data.append(car.to_dict())  # Převedeme Car na slovník
        self._save_to_file(data)
    
    def update_car(self, car: Car):
        """
        Aktualizuje existující automobil.
        
        Najde automobil podle ID a nahradí jeho data.
        """
        data = self._load_from_file()
        # enumerate() vrací index i hodnotu
        for i, car_data in enumerate(data):
            if car_data['id'] == car.id:
                data[i] = car.to_dict()
                break  # Ukončíme cyklus po nalezení
        self._save_to_file(data)
    
    def delete_car(self, car_id: int):
        """
        Smaže automobil podle ID.
        
        Použijeme list comprehension pro filtrování.
        """
        data = self._load_from_file()
        # Vytvoříme nový seznam bez smazaného automobilu
        data = [car_data for car_data in data if car_data['id'] != car_id]
        self._save_to_file(data)
```

#### Co jsme se naučili:

```
┌────────────────────────────────────────────────────────────────┐
│                 KLÍČOVÉ KONCEPTY - DATOVÁ VRSTVA               │
├────────────────────────────────────────────────────────────────┤
│                                                                 │
│  1. PRÁCE SE SOUBORY                                           │
│     └── open(), with statement, read/write modes               │
│                                                                 │
│  2. JSON FORMÁT                                                │
│     └── json.load() - načítání                                 │
│     └── json.dump() - ukládání                                 │
│                                                                 │
│  3. PRIVÁTNÍ METODY (začínají _)                               │
│     └── Konvence značící, že metoda je interní                 │
│                                                                 │
│  4. EXCEPTION HANDLING (try/except)                            │
│     └── Ošetření chyb při práci se soubory                     │
│                                                                 │
│  5. LIST COMPREHENSION                                         │
│     └── [x for x in data if podmínka]                          │
│                                                                 │
└────────────────────────────────────────────────────────────────┘
```

---

### KROK 4: Vytvoření ViewModelu

**Účel:** ViewModel obsahuje veškerou logiku aplikace. Je prostředníkem mezi View (UI) a Model (data).

#### Kód BEZ komentářů:

```python
from typing import List, Callable
from models.car import Car
from data.json_service import JsonDataService


class CarViewModel:
    
    def __init__(self):
        self._data_service = JsonDataService()
        self._cars: List[Car] = []
        self._observers: List[Callable] = []
        self._load_cars()
    
    def _load_cars(self):
        self._cars = self._data_service.get_all_cars()
    
    def add_observer(self, callback: Callable):
        self._observers.append(callback)
    
    def _notify_observers(self):
        for callback in self._observers:
            callback()
    
    def get_all_cars(self) -> List[Car]:
        return self._cars.copy()
    
    def add_car(self, brand: str, model: str, year: int, price: float,
                color: str, mileage: int) -> Car:
        new_car = Car(
            brand=brand,
            model=model,
            year=year,
            price=price,
            color=color,
            mileage=mileage
        )
        
        self._cars.append(new_car)
        self._data_service.save_car(new_car)
        self._notify_observers()
        
        return new_car
    
    def update_car(self, car_id: int, brand: str = None, model: str = None,
                   year: int = None, price: float = None, color: str = None,
                   mileage: int = None) -> Car:
        for car in self._cars:
            if car.id == car_id:
                car.update(
                    brand=brand,
                    model=model,
                    year=year,
                    price=price,
                    color=color,
                    mileage=mileage
                )
                self._data_service.update_car(car)
                self._notify_observers()
                return car
        return None
    
    def delete_car(self, car_id: int) -> bool:
        for i, car in enumerate(self._cars):
            if car.id == car_id:
                del self._cars[i]
                self._data_service.delete_car(car_id)
                self._notify_observers()
                return True
        return False
    
    def get_car_by_id(self, car_id: int) -> Car:
        for car in self._cars:
            if car.id == car_id:
                return car
        return None
    
    def get_cars_count(self) -> int:
        return len(self._cars)
    
    def get_total_value(self) -> float:
        return sum(car.price for car in self._cars)
```

#### Kód S komentáři:

```python
from typing import List, Callable
from models.car import Car
from data.json_service import JsonDataService


class CarViewModel:
    """
    ViewModel pro správu automobilů.
    
    Tato třída implementuje:
    1. CRUD operace (Create, Read, Update, Delete)
    2. Observer pattern pro notifikaci View o změnách
    3. Vrstvu mezi UI a datovou vrstvou
    """
    
    def __init__(self):
        """
        Konstruktor ViewModelu.
        """
        # Vytvoříme instanci datové služby
        self._data_service = JsonDataService()
        # Seznam automobilů v paměti
        self._cars: List[Car] = []
        # Seznam pozorovatelů (Observer pattern)
        self._observers: List[Callable] = []
        # Načteme data při startu
        self._load_cars()
    
    def _load_cars(self):
        """
        Načte automobily z datového úložiště do paměti.
        """
        self._cars = self._data_service.get_all_cars()
    
    def add_observer(self, callback: Callable):
        """
        Přidá pozorovatele (Observer pattern).
        
        Observer pattern umožňuje automatickou aktualizaci UI
        při změně dat. View se zaregistruje jako pozorovatel
        a bude notifikován při každé změně.
        
        Parametry:
            callback: Funkce, která se zavolá při změně
        """
        self._observers.append(callback)
    
    def _notify_observers(self):
        """
        Notifikuje všechny pozorovatele o změně.
        
        Tato metoda se volá po každé změně dat.
        Každý zaregistrovaný pozorovatel dostane notifikaci.
        """
        for callback in self._observers:
            callback()
    
    def get_all_cars(self) -> List[Car]:
        """
        Vrátí seznam všech automobilů.
        
        Vracíme kopii seznamu (.copy()), abychom zabránili
        nechtěným změnám originálního seznamu zvenčí.
        """
        return self._cars.copy()
    
    def add_car(self, brand: str, model: str, year: int, price: float,
                color: str, mileage: int) -> Car:
        """
        Přidá nový automobil.
        
        1. Vytvoří novou instanci Car
        2. Přidá ji do seznamu v paměti
        3. Uloží do JSON
        4. Notifikuje pozorovatele
        
        Vrací:
            Car: Nově vytvořená instance
        """
        # Vytvoříme novou instanci
        new_car = Car(
            brand=brand,
            model=model,
            year=year,
            price=price,
            color=color,
            mileage=mileage
        )
        
        # Přidáme do lokálního seznamu
        self._cars.append(new_car)
        # Uložíme do JSON
        self._data_service.save_car(new_car)
        # Informujeme View o změně
        self._notify_observers()
        
        return new_car
    
    def update_car(self, car_id: int, **kwargs) -> Car:
        """
        Aktualizuje existující automobil.
        
        Najde automobil podle ID a aktualizuje jeho atributy.
        """
        for car in self._cars:
            if car.id == car_id:
                # Použijeme metodu update z modelu Car
                car.update(**kwargs)
                # Uložíme změny do JSON
                self._data_service.update_car(car)
                # Notifikujeme pozorovatele
                self._notify_observers()
                return car
        return None
    
    def delete_car(self, car_id: int) -> bool:
        """
        Smaže automobil.
        
        Vrací:
            bool: True pokud byl smazán, False pokud nebyl nalezen
        """
        for i, car in enumerate(self._cars):
            if car.id == car_id:
                # Smažeme z lokálního seznamu
                del self._cars[i]
                # Smažeme z JSON
                self._data_service.delete_car(car_id)
                # Notifikujeme pozorovatele
                self._notify_observers()
                return True
        return False
    
    def get_car_by_id(self, car_id: int) -> Car:
        """
        Najde automobil podle ID.
        """
        for car in self._cars:
            if car.id == car_id:
                return car
        return None
    
    def get_cars_count(self) -> int:
        """
        Vrátí počet automobilů.
        """
        return len(self._cars)
    
    def get_total_value(self) -> float:
        """
        Vypočítá celkovou hodnotu všech automobilů.
        
        Použijeme sum() s generátorem pro elegantní řešení.
        """
        return sum(car.price for car in self._cars)
```

#### Observer Pattern - vizualizace:

```
┌─────────────────────────────────────────────────────────────────┐
│                      OBSERVER PATTERN                            │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│   1. View se zaregistruje jako pozorovatel:                     │
│      ┌─────────┐                    ┌───────────────┐           │
│      │  View   │ ─── add_observer ──►│  ViewModel   │           │
│      └─────────┘                    └───────────────┘           │
│                                                                  │
│   2. Uživatel provede akci (např. přidá auto):                  │
│      ┌─────────┐                    ┌───────────────┐           │
│      │  View   │ ─── add_car() ────►│  ViewModel   │           │
│      └─────────┘                    └───────────────┘           │
│                                                                  │
│   3. ViewModel notifikuje všechny pozorovatele:                 │
│      ┌─────────┐                    ┌───────────────┐           │
│      │  View   │ ◄── callback() ────│  ViewModel   │           │
│      └─────────┘                    └───────────────┘           │
│                                                                  │
│   4. View se automaticky aktualizuje                            │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

---

### KROK 5: Vytvoření UI komponent

#### 5.1 Tabulka (CarTable)

**Účel:** Zobrazuje seznam automobilů v tabulkovém formátu.

#### Kód BEZ komentářů:

```python
import tkinter as tk
from tkinter import ttk
from typing import Callable, List
from models.car import Car


class CarTable(ttk.Frame):
    
    COLUMNS = ('id', 'brand', 'model', 'year', 'price', 'color', 'mileage')
    COLUMN_NAMES = {
        'id': 'ID',
        'brand': 'Značka',
        'model': 'Model',
        'year': 'Rok',
        'price': 'Cena (Kč)',
        'color': 'Barva',
        'mileage': 'Najeto (km)'
    }
    
    def __init__(self, parent, on_select: Callable = None):
        super().__init__(parent)
        
        self.on_select = on_select
        self._create_widgets()
        self._configure_columns()
        self._bind_events()
    
    def _create_widgets(self):
        self.tree = ttk.Treeview(
            self,
            columns=self.COLUMNS,
            show='headings',
            selectmode='browse'
        )
        
        self.scrollbar = ttk.Scrollbar(
            self,
            orient=tk.VERTICAL,
            command=self.tree.yview
        )
        self.tree.configure(yscrollcommand=self.scrollbar.set)
        
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    def _configure_columns(self):
        for col in self.COLUMNS:
            self.tree.heading(col, text=self.COLUMN_NAMES[col])
    
    def _bind_events(self):
        self.tree.bind('<<TreeviewSelect>>', self._on_row_select)
    
    def _on_row_select(self, event):
        if self.on_select:
            selected = self.get_selected_car_id()
            if selected is not None:
                self.on_select(selected)
    
    def refresh(self, cars: List[Car]):
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        for car in cars:
            values = (
                car.id,
                car.brand,
                car.model,
                car.year,
                f"{car.price:,.0f}",
                car.color,
                f"{car.mileage:,}"
            )
            self.tree.insert('', tk.END, values=values, iid=str(car.id))
    
    def get_selected_car_id(self) -> int:
        selection = self.tree.selection()
        if selection:
            return int(selection[0])
        return None
```

#### Kód S komentáři:

```python
import tkinter as tk
from tkinter import ttk
from typing import Callable, List
from models.car import Car


class CarTable(ttk.Frame):
    """
    Komponenta tabulky automobilů.
    
    Dědí od ttk.Frame - to umožňuje snadné vložení do okna.
    Dědičnost znamená, že CarTable JE ttk.Frame s rozšířenou funkcionalitou.
    """
    
    # Konstanty třídy - definice sloupců
    COLUMNS = ('id', 'brand', 'model', 'year', 'price', 'color', 'mileage')
    COLUMN_NAMES = {
        'id': 'ID',
        'brand': 'Značka',
        'model': 'Model',
        'year': 'Rok',
        'price': 'Cena (Kč)',
        'color': 'Barva',
        'mileage': 'Najeto (km)'
    }
    
    def __init__(self, parent, on_select: Callable = None):
        """
        Konstruktor tabulky.
        
        Parametry:
            parent: Rodičovský widget (okno nebo frame)
            on_select: Callback funkce volaná při výběru řádku
        """
        # Voláme konstruktor rodičovské třídy
        super().__init__(parent)
        
        # Uložíme callback pro výběr
        self.on_select = on_select
        
        # Vytvoříme komponenty
        self._create_widgets()
        self._configure_columns()
        self._bind_events()
    
    def _create_widgets(self):
        """
        Vytvoří widgety tabulky.
        
        Treeview je Tkinter widget pro zobrazení dat v tabulce/stromu.
        """
        # Vytvoříme Treeview (tabulku)
        self.tree = ttk.Treeview(
            self,                    # Rodič je tento Frame
            columns=self.COLUMNS,    # Názvy sloupců
            show='headings',         # Zobrazíme pouze hlavičky (ne stromovou strukturu)
            selectmode='browse'      # Lze vybrat pouze jeden řádek
        )
        
        # Vytvoříme scrollbar (posuvník)
        self.scrollbar = ttk.Scrollbar(
            self,
            orient=tk.VERTICAL,         # Vertikální posuvník
            command=self.tree.yview     # Propojíme s tabulkou
        )
        # Propojíme tabulku se scrollbarem
        self.tree.configure(yscrollcommand=self.scrollbar.set)
        
        # Rozmístíme widgety pomocí pack()
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    def _configure_columns(self):
        """
        Nastaví hlavičky sloupců.
        """
        for col in self.COLUMNS:
            self.tree.heading(col, text=self.COLUMN_NAMES[col])
    
    def _bind_events(self):
        """
        Naváže události na widgety.
        
        bind() propojí událost (event) s funkcí (handler).
        <<TreeviewSelect>> je virtuální událost výběru řádku.
        """
        self.tree.bind('<<TreeviewSelect>>', self._on_row_select)
    
    def _on_row_select(self, event):
        """
        Handler pro výběr řádku.
        
        Zavolá se při kliknutí na řádek v tabulce.
        """
        if self.on_select:
            selected = self.get_selected_car_id()
            if selected is not None:
                # Zavoláme callback s ID vybraného auta
                self.on_select(selected)
    
    def refresh(self, cars: List[Car]):
        """
        Obnoví data v tabulce.
        
        1. Smaže všechny stávající řádky
        2. Vloží nová data
        """
        # Smažeme existující řádky
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Vložíme nová data
        for car in cars:
            values = (
                car.id,
                car.brand,
                car.model,
                car.year,
                f"{car.price:,.0f}",  # Formátování čísla s oddělovači
                car.color,
                f"{car.mileage:,}"
            )
            # iid = interní ID řádku (použijeme ID auta)
            self.tree.insert('', tk.END, values=values, iid=str(car.id))
    
    def get_selected_car_id(self) -> int:
        """
        Vrátí ID vybraného automobilu.
        """
        selection = self.tree.selection()
        if selection:
            return int(selection[0])
        return None
```

---

#### 5.2 Formulář (CarFormDialog)

**Účel:** Dialogové okno pro přidání nebo editaci automobilu.

Hlavní části:

```python
class CarFormDialog(tk.Toplevel):
    """
    Toplevel = nové okno (dialog)
    
    Toto okno obsahuje formulář pro zadání údajů o automobilu.
    Lze použít pro přidání nového i editaci existujícího auta.
    """
```

---

#### 5.3 Hlavní okno (MainWindow)

**Účel:** Hlavní okno aplikace, které spojuje všechny komponenty dohromady.

---

### KROK 6: Spuštění aplikace (main.py)

```python
from ui.main_window import MainWindow


def main():
    """
    Hlavní funkce aplikace.
    """
    app = MainWindow()  # Vytvoříme instanci hlavního okna
    app.run()           # Spustíme aplikaci


if __name__ == "__main__":
    main()
```

#### Co znamená `if __name__ == "__main__"`?

```
┌────────────────────────────────────────────────────────────────┐
│                    __name__ == "__main__"                       │
├────────────────────────────────────────────────────────────────┤
│                                                                 │
│  Tento kód se spustí POUZE pokud je soubor spuštěn přímo:      │
│                                                                 │
│  python main.py        ← __name__ == "__main__" (spustí se)    │
│                                                                 │
│  import main           ← __name__ == "main" (nespustí se)      │
│                                                                 │
│  Toto umožňuje:                                                │
│  1. Spouštět soubor jako hlavní program                        │
│  2. Importovat z něj funkce bez spuštění main()                │
│                                                                 │
└────────────────────────────────────────────────────────────────┘
```

---

## 🚀 Jak spustit aplikaci

1. Otevřete terminál v adresáři projektu
2. Spusťte příkaz:

```bash
python main.py
```

---

## 🎮 Jak používat aplikaci

### Přidání automobilu:
1. Klikněte na tlačítko **"➕ Přidat auto"**
2. Vyplňte formulář
3. Klikněte na **"Uložit"**

### Úprava automobilu:
1. Klikněte na řádek v tabulce
2. Klikněte na tlačítko **"✏️ Upravit"**
3. Upravte údaje ve formuláři
4. Klikněte na **"Uložit"**

### Smazání automobilu:
1. Klikněte na řádek v tabulce
2. Klikněte na tlačítko **"🗑️ Smazat"**
3. Potvrďte smazání

---

## 📊 Tok dat v aplikaci

```
┌─────────────────────────────────────────────────────────────────┐
│                        TOK DAT V APLIKACI                        │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  UŽIVATEL                                                        │
│     │                                                            │
│     │ klikne na "Přidat"                                        │
│     ▼                                                            │
│  ┌──────────────────┐                                           │
│  │       VIEW       │  (MainWindow)                             │
│  │  CarFormDialog   │                                           │
│  └────────┬─────────┘                                           │
│           │ volá add_car()                                      │
│           ▼                                                      │
│  ┌──────────────────┐                                           │
│  │    VIEWMODEL     │  (CarViewModel)                           │
│  │  - vytvoří Car   │                                           │
│  │  - přidá do _cars│                                           │
│  └────────┬─────────┘                                           │
│           │ volá save_car()                                     │
│           ▼                                                      │
│  ┌──────────────────┐                                           │
│  │  DATA SERVICE    │  (JsonDataService)                        │
│  │  - uloží do JSON │                                           │
│  └────────┬─────────┘                                           │
│           │                                                      │
│           ▼                                                      │
│  ┌──────────────────┐                                           │
│  │   cars.json      │  (Soubor)                                 │
│  └──────────────────┘                                           │
│                                                                  │
│  Po uložení:                                                     │
│  ┌──────────────────┐                                           │
│  │    VIEWMODEL     │                                           │
│  │  notify_observers│──────────────────────┐                    │
│  └──────────────────┘                      │                    │
│                                             │ callback          │
│                                             ▼                    │
│                                    ┌──────────────────┐         │
│                                    │       VIEW       │         │
│                                    │  refresh_data()  │         │
│                                    │  (tabulka se     │         │
│                                    │   aktualizuje)   │         │
│                                    └──────────────────┘         │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

---

## 📚 Slovníček pojmů

| Pojem | Vysvětlení |
|-------|------------|
| **Třída (Class)** | Šablona pro vytváření objektů. Definuje atributy a metody. |
| **Instance** | Konkrétní objekt vytvořený z třídy. |
| **Konstruktor** | Metoda `__init__`, volaná při vytvoření instance. |
| **Atribut** | Proměnná patřící objektu (self.něco). |
| **Metoda** | Funkce definovaná uvnitř třídy. |
| **Dědičnost** | Třída může dědit vlastnosti od jiné třídy. |
| **MVVM** | Architektonický vzor oddělující Model, View a ViewModel. |
| **Observer** | Návrhový vzor pro notifikaci o změnách. |
| **JSON** | Textový formát pro ukládání strukturovaných dat. |
| **Callback** | Funkce předaná jako parametr, volaná později. |
| **Widget** | Prvek grafického rozhraní (tlačítko, tabulka, ...). |

---

## 🎓 Co jsme se naučili

1. **Objektově orientované programování**
   - Vytváření tříd a instancí
   - Dědičnost (CarTable dědí od ttk.Frame)
   - Zapouzdření (privátní metody s _)

2. **Architektura MVVM**
   - Oddělení zodpovědností
   - ViewModel jako prostředník
   - Observer pattern pro aktualizace

3. **Práce s Tkinter**
   - Vytváření oken a dialogů
   - Tabulka (Treeview)
   - Formuláře a tlačítka
   - Event handling

4. **Práce s daty**
   - Ukládání do JSON
   - Načítání z JSON
   - CRUD operace

---

## ✨ Rozšíření pro pokročilé

Pokud chcete aplikaci rozšířit, zkuste:

1. **Přidat vyhledávání** - filtrování automobilů podle značky nebo ceny
2. **Přidat řazení** - kliknutím na hlavičku sloupce
3. **Přidat validaci** - kontrola SPZ, VIN
4. **Přidat export** - export do CSV nebo PDF
5. **Přidat obrázky** - fotografie automobilů

---

## 🆘 Řešení problémů

### Aplikace se nespustí
- Zkontrolujte, že máte nainstalovaný Python 3
- Zkontrolujte, že jste ve správném adresáři

### Data se neukládají
- Zkontrolujte, že existuje složka `data/`
- Zkontrolujte práva k zápisu

### České znaky se nezobrazují správně
- Ujistěte se, že soubory jsou uloženy v UTF-8

---

## 📝 Licence

Tento projekt je vytvořen pro vzdělávací účely.

---

**Autor:** Výukový materiál pro studenty programování  
**Verze:** 1.0  
**Python:** 3.8+

