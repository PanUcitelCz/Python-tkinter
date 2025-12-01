import json
import os
from typing import List
from models.car import Car


class JsonDataService:
    """
    Služba pro práci s JSON souborem jako datovým úložištěm.
    
    Tato třída zajišťuje persistenci dat - ukládání a načítání
    automobilů do/z JSON souboru. Funguje jako jednoduchá náhrada
    databáze pro výukové účely.
    
    Atributy:
        file_path (str): Cesta k JSON souboru
    """
    
    def __init__(self, file_path: str = "data/cars.json"):
        """
        Inicializace služby pro práci s daty.
        
        Args:
            file_path: Cesta k JSON souboru pro ukládání dat
        """
        self.file_path = file_path
        self._ensure_file_exists()
    
    def _ensure_file_exists(self):
        """
        Zajistí, že JSON soubor existuje.
        Pokud neexistuje, vytvoří prázdný soubor s prázdným polem.
        """
        if not os.path.exists(self.file_path):
            directory = os.path.dirname(self.file_path)
            if directory and not os.path.exists(directory):
                os.makedirs(directory)
            self._save_to_file([])
    
    def _save_to_file(self, data: List[dict]):
        """
        Uloží data do JSON souboru.
        
        Args:
            data: Seznam slovníků k uložení
        """
        with open(self.file_path, 'w', encoding='utf-8') as file:
            json.dump(data, file, indent=4, ensure_ascii=False)
    
    def _load_from_file(self) -> List[dict]:
        """
        Načte data z JSON souboru.
        
        Returns:
            List[dict]: Seznam slovníků s daty automobilů
        """
        try:
            with open(self.file_path, 'r', encoding='utf-8') as file:
                return json.load(file)
        except (json.JSONDecodeError, FileNotFoundError):
            return []
    
    def get_all_cars(self) -> List[Car]:
        """
        Načte všechny automobily z JSON souboru.
        
        Returns:
            List[Car]: Seznam instancí Car
        """
        data = self._load_from_file()
        cars = []
        for car_data in data:
            car = Car.from_dict(car_data)
            cars.append(car)
        return cars
    
    def save_car(self, car: Car):
        """
        Uloží nový automobil do JSON souboru.
        
        Args:
            car: Instance Car k uložení
        """
        data = self._load_from_file()
        data.append(car.to_dict())
        self._save_to_file(data)
    
    def update_car(self, car: Car):
        """
        Aktualizuje existující automobil v JSON souboru.
        
        Args:
            car: Instance Car s aktualizovanými daty
        """
        data = self._load_from_file()
        for i, car_data in enumerate(data):
            if car_data['id'] == car.id:
                data[i] = car.to_dict()
                break
        self._save_to_file(data)
    
    def delete_car(self, car_id: int):
        """
        Smaže automobil z JSON souboru podle ID.
        
        Args:
            car_id: ID automobilu k smazání
        """
        data = self._load_from_file()
        data = [car_data for car_data in data if car_data['id'] != car_id]
        self._save_to_file(data)
    
    def get_car_by_id(self, car_id: int) -> Car:
        """
        Najde automobil podle ID.
        
        Args:
            car_id: ID hledaného automobilu
            
        Returns:
            Car: Nalezená instance nebo None
        """
        data = self._load_from_file()
        for car_data in data:
            if car_data['id'] == car_id:
                return Car.from_dict(car_data)
        return None

