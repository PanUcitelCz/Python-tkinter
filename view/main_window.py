import tkinter as tk
from tkinter import ttk, messagebox
from viewmodels.car_viewmodel import CarViewModel
from ui.car_table import CarTable
from ui.car_form import CarFormDialog


class MainWindow:
    """
    Hlavní okno aplikace Autobazar.
    
    Tato třída je hlavním View v architektuře MVVM.
    Obsahuje všechny UI komponenty a komunikuje s ViewModelem.
    Sama neobsahuje žádnou business logiku - tu deleguje na ViewModel.
    
    Atributy:
        root (tk.Tk): Hlavní okno aplikace
        viewmodel (CarViewModel): ViewModel pro logiku aplikace
        table (CarTable): Komponenta tabulky automobilů
        selected_car_id (int): ID aktuálně vybraného automobilu
    """
    
    WINDOW_WIDTH = 900
    WINDOW_HEIGHT = 600
    WINDOW_TITLE = "🚗 Autobazar - MVVM Demo"
    
    def __init__(self):
        """
        Inicializace hlavního okna aplikace.
        """
        self.root = tk.Tk()
        self.viewmodel = CarViewModel()
        self.selected_car_id = None
        
        self._configure_window()
        self._configure_styles()
        self._create_widgets()
        self._bind_viewmodel()
        self._refresh_data()
    
    def _configure_window(self):
        """
        Nastaví vlastnosti hlavního okna.
        """
        self.root.title(self.WINDOW_TITLE)
        self.root.geometry(f"{self.WINDOW_WIDTH}x{self.WINDOW_HEIGHT}")
        self.root.minsize(800, 500)
        
        self.root.configure(bg='#f0f0f0')
        
        self._center_window()
    
    def _center_window(self):
        """
        Vycentruje okno na obrazovce.
        """
        self.root.update_idletasks()
        x = (self.root.winfo_screenwidth() // 2) - (self.WINDOW_WIDTH // 2)
        y = (self.root.winfo_screenheight() // 2) - (self.WINDOW_HEIGHT // 2)
        self.root.geometry(f"{self.WINDOW_WIDTH}x{self.WINDOW_HEIGHT}+{x}+{y}")
    
    def _configure_styles(self):
        """
        Nastaví styly pro ttk widgety.
        """
        style = ttk.Style()
        style.theme_use('clam')
        
        style.configure('Title.TLabel', font=('Segoe UI', 18, 'bold'))
        style.configure('Stats.TLabel', font=('Segoe UI', 11))
        style.configure('TButton', font=('Segoe UI', 10), padding=8)
        style.configure('Accent.TButton', font=('Segoe UI', 10, 'bold'))
    
    def _create_widgets(self):
        """
        Vytvoří a rozmístí všechny widgety okna.
        """
        main_container = ttk.Frame(self.root, padding=20)
        main_container.pack(fill=tk.BOTH, expand=True)
        
        self._create_header(main_container)
        self._create_toolbar(main_container)
        self._create_table(main_container)
        self._create_status_bar(main_container)
    
    def _create_header(self, parent):
        """
        Vytvoří hlavičku aplikace.
        
        Args:
            parent: Rodičovský widget
        """
        header_frame = ttk.Frame(parent)
        header_frame.pack(fill=tk.X, pady=(0, 15))
        
        title_label = ttk.Label(
            header_frame,
            text="🚗 Autobazar Manager",
            style='Title.TLabel'
        )
        title_label.pack(side=tk.LEFT)
        
        self.stats_label = ttk.Label(
            header_frame,
            text="",
            style='Stats.TLabel'
        )
        self.stats_label.pack(side=tk.RIGHT)
    
    def _create_toolbar(self, parent):
        """
        Vytvoří panel nástrojů s tlačítky.
        
        Args:
            parent: Rodičovský widget
        """
        toolbar_frame = ttk.Frame(parent)
        toolbar_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.add_btn = ttk.Button(
            toolbar_frame,
            text="➕ Přidat auto",
            command=self._on_add_car,
            style='Accent.TButton'
        )
        self.add_btn.pack(side=tk.LEFT, padx=(0, 5))
        
        self.edit_btn = ttk.Button(
            toolbar_frame,
            text="✏️ Upravit",
            command=self._on_edit_car,
            state=tk.DISABLED
        )
        self.edit_btn.pack(side=tk.LEFT, padx=5)
        
        self.delete_btn = ttk.Button(
            toolbar_frame,
            text="🗑️ Smazat",
            command=self._on_delete_car,
            state=tk.DISABLED
        )
        self.delete_btn.pack(side=tk.LEFT, padx=5)
        
        separator = ttk.Separator(toolbar_frame, orient=tk.VERTICAL)
        separator.pack(side=tk.LEFT, fill=tk.Y, padx=15)
        
        self.refresh_btn = ttk.Button(
            toolbar_frame,
            text="🔄 Obnovit",
            command=self._refresh_data
        )
        self.refresh_btn.pack(side=tk.LEFT, padx=5)
    
    def _create_table(self, parent):
        """
        Vytvoří tabulku automobilů.
        
        Args:
            parent: Rodičovský widget
        """
        table_frame = ttk.LabelFrame(parent, text="Seznam automobilů", padding=10)
        table_frame.pack(fill=tk.BOTH, expand=True)
        
        self.table = CarTable(table_frame, on_select=self._on_car_selected)
        self.table.pack(fill=tk.BOTH, expand=True)
    
    def _create_status_bar(self, parent):
        """
        Vytvoří stavový řádek.
        
        Args:
            parent: Rodičovský widget
        """
        status_frame = ttk.Frame(parent)
        status_frame.pack(fill=tk.X, pady=(10, 0))
        
        self.status_label = ttk.Label(
            status_frame,
            text="Připraveno",
            font=('Segoe UI', 9)
        )
        self.status_label.pack(side=tk.LEFT)
        
        version_label = ttk.Label(
            status_frame,
            text="MVVM Demo v1.0",
            font=('Segoe UI', 9)
        )
        version_label.pack(side=tk.RIGHT)
    
    def _bind_viewmodel(self):
        """
        Napojí View na ViewModel pomocí Observer patternu.
        """
        self.viewmodel.add_observer(self._on_data_changed)
    
    def _on_data_changed(self):
        """
        Callback volaný při změně dat ve ViewModelu.
        """
        self._refresh_data()
    
    def _refresh_data(self):
        """
        Obnoví zobrazení dat z ViewModelu.
        """
        cars = self.viewmodel.get_all_cars()
        self.table.refresh(cars)
        self._update_stats()
        self._update_button_states()
    
    def _update_stats(self):
        """
        Aktualizuje statistiky v hlavičce.
        """
        count = self.viewmodel.get_cars_count()
        total = self.viewmodel.get_total_value()
        self.stats_label.configure(
            text=f"Počet vozidel: {count} | Celková hodnota: {total:,.0f} Kč".replace(',', ' ')
        )
    
    def _update_button_states(self):
        """
        Aktualizuje stav tlačítek podle výběru.
        """
        if self.selected_car_id is not None:
            self.edit_btn.configure(state=tk.NORMAL)
            self.delete_btn.configure(state=tk.NORMAL)
        else:
            self.edit_btn.configure(state=tk.DISABLED)
            self.delete_btn.configure(state=tk.DISABLED)
    
    def _on_car_selected(self, car_id: int):
        """
        Handler pro výběr automobilu v tabulce.
        
        Args:
            car_id: ID vybraného automobilu
        """
        self.selected_car_id = car_id
        self._update_button_states()
        
        car = self.viewmodel.get_car_by_id(car_id)
        if car:
            self.status_label.configure(text=f"Vybráno: {car}")
    
    def _on_add_car(self):
        """
        Handler pro tlačítko Přidat.
        """
        def on_save(data):
            self.viewmodel.add_car(**data)
            self.status_label.configure(text="Automobil byl přidán")
        
        CarFormDialog(self.root, on_save=on_save)
    
    def _on_edit_car(self):
        """
        Handler pro tlačítko Upravit.
        """
        if self.selected_car_id is None:
            return
        
        car = self.viewmodel.get_car_by_id(self.selected_car_id)
        if not car:
            return
        
        def on_save(data):
            self.viewmodel.update_car(self.selected_car_id, **data)
            self.status_label.configure(text="Automobil byl aktualizován")
        
        CarFormDialog(self.root, car=car, on_save=on_save)
    
    def _on_delete_car(self):
        """
        Handler pro tlačítko Smazat.
        """
        if self.selected_car_id is None:
            return
        
        car = self.viewmodel.get_car_by_id(self.selected_car_id)
        if not car:
            return
        
        confirmed = messagebox.askyesno(
            "Potvrdit smazání",
            f"Opravdu chcete smazat automobil:\n{car}?",
            icon='warning'
        )
        
        if confirmed:
            self.viewmodel.delete_car(self.selected_car_id)
            self.selected_car_id = None
            self.table.clear_selection()
            self.status_label.configure(text="Automobil byl smazán")
    
    def run(self):
        """
        Spustí hlavní smyčku aplikace.
        """
        self.root.mainloop()

