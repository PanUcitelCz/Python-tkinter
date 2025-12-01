from typing import List, Callable
from models.car import Car
from data.json_service import JsonDataService


class CarViewModel:
    """
    ViewModel pro správu automobilů v architektuře MVVM.
    
    Tato třída slouží jako prostředník mezi View (UI) a Model (Car).
    Obsahuje veškerou logiku aplikace a komunikuje s datovou vrstvou.
    View se pouze stará o zobrazení a volá metody ViewModelu.
    
    Atributy:
        _data_service (JsonDataService): Služba pro práci s daty
        _cars (List[Car]): Seznam všech automobilů v paměti
        _observers (List[Callable]): Seznam callback funkcí pro notifikaci změn
    """
    
    def __init__(self):
        """
        Inicializace ViewModelu.
        Načte data z JSON souboru do paměti.
        """
        self._data_service = JsonDataService()
        self._cars: List[Car] = []
        self._observers: List[Callable] = []
        self._load_cars()
    
    def _load_cars(self):
        """
        Načte všechny automobily z datového úložiště.
        """
        self._cars = self._data_service.get_all_cars()
    
    def add_observer(self, callback: Callable):
        """
        Přidá pozorovatele, který bude notifikován při změně dat.
        Toto je implementace Observer patternu pro aktualizaci UI.
        
        Args:
            callback: Funkce, která se zavolá při změně dat
        """
        self._observers.append(callback)
    
    def _notify_observers(self):
        """
        Notifikuje všechny pozorovatele o změně dat.
        Každý pozorovatel (View) se sám aktualizuje.
        """
        for callback in self._observers:
            callback()
    
    def get_all_cars(self) -> List[Car]:
        """
        Vrátí seznam všech automobilů.
        
        Returns:
            List[Car]: Kopie seznamu automobilů
        """
        return self._cars.copy()
    
    def add_car(self, brand: str, model: str, year: int, price: float,
                color: str, mileage: int) -> Car:
        """
        Přidá nový automobil do systému.
        
        Args:
            brand: Značka automobilu
            model: Model automobilu
            year: Rok výroby
            price: Cena v Kč
            color: Barva automobilu
            mileage: Počet najetých kilometrů
            
        Returns:
            Car: Nově vytvořená instance automobilu
        """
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
        """
        Aktualizuje existující automobil.
        
        Args:
            car_id: ID automobilu k aktualizaci
            brand: Nová značka (volitelné)
            model: Nový model (volitelné)
            year: Nový rok výroby (volitelné)
            price: Nová cena (volitelné)
            color: Nová barva (volitelné)
            mileage: Nový počet km (volitelné)
            
        Returns:
            Car: Aktualizovaná instance automobilu nebo None
        """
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
        """
        Smaže automobil ze systému.
        
        Args:
            car_id: ID automobilu k smazání
            
        Returns:
            bool: True pokud byl automobil smazán, jinak False
        """
        for i, car in enumerate(self._cars):
            if car.id == car_id:
                del self._cars[i]
                self._data_service.delete_car(car_id)
                self._notify_observers()
                return True
        return False
    
    def get_car_by_id(self, car_id: int) -> Car:
        """
        Najde automobil podle ID.
        
        Args:
            car_id: ID hledaného automobilu
            
        Returns:
            Car: Nalezená instance nebo None
        """
        for car in self._cars:
            if car.id == car_id:
                return car
        return None
    
    def get_cars_count(self) -> int:
        """
        Vrátí počet automobilů v systému.
        
        Returns:
            int: Počet automobilů
        """
        return len(self._cars)
    
    def get_total_value(self) -> float:
        """
        Vypočítá celkovou hodnotu všech automobilů.
        
        Returns:
            float: Celková hodnota v Kč
        """
        return sum(car.price for car in self._cars)

