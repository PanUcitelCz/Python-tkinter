class Car:
    """
    Třída reprezentující automobil v autobazaru.
    
    Tato třída slouží jako datový model v architektuře MVVM.
    Každá instance představuje jeden automobil se všemi jeho vlastnostmi.
    
    Atributy:
        id (int): Unikátní identifikátor automobilu
        brand (str): Značka automobilu (např. "Škoda", "BMW")
        model (str): Model automobilu (např. "Octavia", "X5")
        year (int): Rok výroby
        price (float): Cena v Kč
        color (str): Barva automobilu
        mileage (int): Počet najetých kilometrů
    """
    
    _id_counter = 0
    
    def __init__(self, brand: str, model: str, year: int, price: float, 
                 color: str, mileage: int, car_id: int = None):
        """
        Inicializace nové instance automobilu.
        
        Args:
            brand: Značka automobilu
            model: Model automobilu
            year: Rok výroby
            price: Cena v Kč
            color: Barva automobilu
            mileage: Počet najetých kilometrů
            car_id: Volitelný ID (použije se při načítání z JSON)
        """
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
        """
        Převede instanci automobilu na slovník pro uložení do JSON.
        
        Returns:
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
        Vytvoří instanci automobilu ze slovníku (načtení z JSON).
        
        Args:
            data: Slovník s daty automobilu
            
        Returns:
            Car: Nová instance automobilu
        """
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
        """
        Aktualizuje atributy automobilu.
        
        Args:
            brand: Nová značka (volitelné)
            model: Nový model (volitelné)
            year: Nový rok výroby (volitelné)
            price: Nová cena (volitelné)
            color: Nová barva (volitelné)
            mileage: Nový počet km (volitelné)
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
        """Textová reprezentace automobilu."""
        return f"{self.brand} {self.model} ({self.year}) - {self.price:,.0f} Kč"
    
    def __repr__(self) -> str:
        """Reprezentace pro debugging."""
        return f"Car(id={self.id}, brand='{self.brand}', model='{self.model}')"

