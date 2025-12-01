import tkinter as tk
from tkinter import ttk, messagebox
from typing import Callable, Dict
from models.car import Car


class CarFormDialog(tk.Toplevel):
    """
    Dialogové okno pro přidání nebo editaci automobilu.
    
    Tato třída vytváří modální dialog s formulářem pro zadání
    údajů o automobilu. Lze použít pro přidání nového auta
    i pro editaci existujícího.
    
    Atributy:
        car (Car): Instance automobilu pro editaci (nebo None pro nový)
        on_save (Callable): Callback pro uložení dat
        entries (Dict): Slovník vstupních polí
        result (Dict): Výsledek dialogu
    """
    
    FIELDS = [
        ('brand', 'Značka:', 'text'),
        ('model', 'Model:', 'text'),
        ('year', 'Rok výroby:', 'int'),
        ('price', 'Cena (Kč):', 'float'),
        ('color', 'Barva:', 'text'),
        ('mileage', 'Najeto (km):', 'int')
    ]
    
    def __init__(self, parent, car: Car = None, on_save: Callable = None):
        """
        Inicializace dialogového okna.
        
        Args:
            parent: Rodičovské okno
            car: Instance Car pro editaci (None pro nový automobil)
            on_save: Callback funkce volaná po uložení
        """
        super().__init__(parent)
        
        self.car = car
        self.on_save = on_save
        self.entries: Dict[str, ttk.Entry] = {}
        self.result = None
        
        self._configure_window()
        self._create_widgets()
        self._fill_form()
        self._center_window()
        
        self.grab_set()
        self.focus_set()
    
    def _configure_window(self):
        """
        Nastaví vlastnosti dialogového okna.
        """
        title = "Editovat automobil" if self.car else "Přidat automobil"
        self.title(title)
        self.resizable(False, False)
        self.configure(padx=20, pady=20)
        
        self.protocol("WM_DELETE_WINDOW", self._on_cancel)
    
    def _create_widgets(self):
        """
        Vytvoří widgety formuláře.
        """
        main_frame = ttk.Frame(self)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        for i, (field_name, label_text, field_type) in enumerate(self.FIELDS):
            label = ttk.Label(main_frame, text=label_text, font=('Segoe UI', 10))
            label.grid(row=i, column=0, sticky=tk.W, pady=5, padx=(0, 10))
            
            entry = ttk.Entry(main_frame, width=30, font=('Segoe UI', 10))
            entry.grid(row=i, column=1, sticky=tk.EW, pady=5)
            
            self.entries[field_name] = entry
        
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=len(self.FIELDS), column=0, columnspan=2, pady=(20, 0))
        
        save_btn = ttk.Button(
            button_frame,
            text="Uložit",
            command=self._on_save,
            width=12
        )
        save_btn.pack(side=tk.LEFT, padx=5)
        
        cancel_btn = ttk.Button(
            button_frame,
            text="Zrušit",
            command=self._on_cancel,
            width=12
        )
        cancel_btn.pack(side=tk.LEFT, padx=5)
        
        self.bind('<Return>', lambda e: self._on_save())
        self.bind('<Escape>', lambda e: self._on_cancel())
    
    def _fill_form(self):
        """
        Vyplní formulář daty z existujícího automobilu.
        """
        if self.car:
            self.entries['brand'].insert(0, self.car.brand)
            self.entries['model'].insert(0, self.car.model)
            self.entries['year'].insert(0, str(self.car.year))
            self.entries['price'].insert(0, str(self.car.price))
            self.entries['color'].insert(0, self.car.color)
            self.entries['mileage'].insert(0, str(self.car.mileage))
    
    def _validate_form(self) -> Dict:
        """
        Validuje data z formuláře.
        
        Returns:
            Dict: Validovaná data nebo None při chybě
        """
        data = {}
        
        for field_name, label_text, field_type in self.FIELDS:
            value = self.entries[field_name].get().strip()
            
            if not value:
                messagebox.showerror(
                    "Chyba",
                    f"Pole '{label_text.rstrip(':')}' je povinné!",
                    parent=self
                )
                self.entries[field_name].focus_set()
                return None
            
            try:
                if field_type == 'int':
                    data[field_name] = int(value)
                elif field_type == 'float':
                    data[field_name] = float(value)
                else:
                    data[field_name] = value
            except ValueError:
                messagebox.showerror(
                    "Chyba",
                    f"Pole '{label_text.rstrip(':')}' musí být číslo!",
                    parent=self
                )
                self.entries[field_name].focus_set()
                return None
        
        current_year = 2025
        if data['year'] < 1900 or data['year'] > current_year + 1:
            messagebox.showerror(
                "Chyba",
                f"Rok výroby musí být mezi 1900 a {current_year + 1}!",
                parent=self
            )
            self.entries['year'].focus_set()
            return None
        
        if data['price'] <= 0:
            messagebox.showerror(
                "Chyba",
                "Cena musí být kladné číslo!",
                parent=self
            )
            self.entries['price'].focus_set()
            return None
        
        if data['mileage'] < 0:
            messagebox.showerror(
                "Chyba",
                "Počet kilometrů nemůže být záporný!",
                parent=self
            )
            self.entries['mileage'].focus_set()
            return None
        
        return data
    
    def _on_save(self):
        """
        Handler pro tlačítko Uložit.
        """
        data = self._validate_form()
        if data:
            self.result = data
            if self.on_save:
                self.on_save(data)
            self.destroy()
    
    def _on_cancel(self):
        """
        Handler pro tlačítko Zrušit.
        """
        self.result = None
        self.destroy()
    
    def _center_window(self):
        """
        Vycentruje okno na obrazovce.
        """
        self.update_idletasks()
        width = self.winfo_width()
        height = self.winfo_height()
        x = (self.winfo_screenwidth() // 2) - (width // 2)
        y = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f'+{x}+{y}')

