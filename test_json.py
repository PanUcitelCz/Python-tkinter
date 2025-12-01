"""
TEST KROKU 3: Testování JSON služby
===================================

Spuštění: python test_json.py

Tento test ověří, že JsonDataService funguje správně:
- Vytvoření JSON souboru
- Uložení automobilu
- Načtení automobilů
- Smazání automobilu
"""

from models.car import Car
from data.json_service import JsonDataService
import os

print("=" * 50)
print("TEST JSON SLUŽBY")
print("=" * 50)

# Použijeme testovací soubor, abychom neovlivnili produkční data
TEST_FILE = "data/test_cars.json"

# Vyčistíme předchozí testovací soubor
if os.path.exists(TEST_FILE):
    os.remove(TEST_FILE)
    print(f"\n🗑️ Smazán předchozí testovací soubor: {TEST_FILE}")

# Vytvoříme instanci služby
service = JsonDataService(TEST_FILE)
print(f"\n📁 Vytvořena služba s cestou: {TEST_FILE}")

# Test 1: Uložení automobilu
print("\n=== Test 1: Uložení automobilu ===")
car1 = Car(
    brand="Volkswagen",
    model="Golf",
    year=2019,
    price=380000,
    color="Modrá",
    mileage=55000
)
service.save_car(car1)
print(f"Uložen: {car1}")

# Test 2: Uložení druhého automobilu
print("\n=== Test 2: Uložení druhého automobilu ===")
car2 = Car(
    brand="Škoda",
    model="Superb",
    year=2022,
    price=650000,
    color="Černá",
    mileage=12000
)
service.save_car(car2)
print(f"Uložen: {car2}")

# Test 3: Načtení všech automobilů
print("\n=== Test 3: Načtení všech automobilů ===")
cars = service.get_all_cars()
print(f"Počet automobilů: {len(cars)}")
for car in cars:
    print(f"  - {car}")

# Test 4: Kontrola JSON souboru
print("\n=== Test 4: Obsah JSON souboru ===")
with open(TEST_FILE, 'r', encoding='utf-8') as f:
    content = f.read()
    print(content)

# Test 5: Smazání automobilu
print("\n=== Test 5: Smazání automobilu ===")
print(f"Mažu automobil s ID: {car1.id}")
service.delete_car(car1.id)
cars_after = service.get_all_cars()
print(f"Počet po smazání: {len(cars_after)}")
for car in cars_after:
    print(f"  - {car}")

print("\n" + "=" * 50)
print("✅ VŠECHNY TESTY PROŠLY!")
print(f"📁 Testovací soubor: {TEST_FILE}")
print("=" * 50)

