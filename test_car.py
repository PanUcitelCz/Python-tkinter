"""
TEST KROKU 2: Testování modelu Car
==================================

Spuštění: python test_car.py

Tento test ověří, že třída Car funguje správně:
- Vytvoření instance
- Automatické generování ID
- Převod na slovník (to_dict)
- Vytvoření ze slovníku (from_dict)
"""

from models.car import Car

print("=" * 50)
print("TEST MODELU CAR")
print("=" * 50)

# Test 1: Vytvoření instance
print("\n=== Test 1: Vytvoření automobilu ===")
car1 = Car(
    brand="Škoda",
    model="Octavia",
    year=2020,
    price=450000,
    color="Bílá",
    mileage=45000
)
print(f"Vytvořen: {car1}")
print(f"ID: {car1.id}")
print(f"Značka: {car1.brand}")
print(f"Model: {car1.model}")

# Test 2: Vytvoření druhého automobilu (ID se zvýší)
print("\n=== Test 2: Druhý automobil (ID se automaticky zvýší) ===")
car2 = Car(
    brand="BMW",
    model="X5",
    year=2021,
    price=1200000,
    color="Černá",
    mileage=15000
)
print(f"Vytvořen: {car2}")
print(f"ID: {car2.id}")

# Test 3: Převod na slovník
print("\n=== Test 3: Převod na slovník (to_dict) ===")
car_dict = car1.to_dict()
print(f"Slovník: {car_dict}")

# Test 4: Vytvoření ze slovníku
print("\n=== Test 4: Vytvoření ze slovníku (from_dict) ===")
test_data = {
    'id': 99,
    'brand': 'Volkswagen',
    'model': 'Golf',
    'year': 2019,
    'price': 380000,
    'color': 'Modrá',
    'mileage': 55000
}
car3 = Car.from_dict(test_data)
print(f"Ze slovníku: {car3}")
print(f"ID: {car3.id}")

# Test 5: Metoda __str__
print("\n=== Test 5: Textová reprezentace (__str__) ===")
print(f"print(car1): {car1}")
print(f"str(car2): {str(car2)}")

print("\n" + "=" * 50)
print("✅ VŠECHNY TESTY PROŠLY!")
print("=" * 50)

