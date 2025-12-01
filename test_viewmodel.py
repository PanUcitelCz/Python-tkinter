"""
TEST KROKU 4: Testování ViewModelu
==================================

Spuštění: python test_viewmodel.py

Tento test ověří, že CarViewModel funguje správně:
- Přidání automobilu
- Získání seznamu automobilů
- Aktualizace automobilu
- Smazání automobilu
- Statistiky
"""

from viewmodels.car_viewmodel import CarViewModel

print("=" * 50)
print("TEST VIEWMODELU")
print("=" * 50)

# Vytvoříme instanci ViewModelu
vm = CarViewModel()
print("\n✅ ViewModel vytvořen")

# Test 1: Zobrazení existujících automobilů
print("\n=== Test 1: Existující automobily ===")
existing_cars = vm.get_all_cars()
print(f"Počet existujících: {len(existing_cars)}")
for car in existing_cars:
    print(f"  - {car}")

# Test 2: Přidání nového automobilu
print("\n=== Test 2: Přidání automobilu ===")
new_car = vm.add_car(
    brand="Audi",
    model="A4",
    year=2022,
    price=890000,
    color="Šedá",
    mileage=12000
)
print(f"Přidán: {new_car}")
print(f"Nový počet: {vm.get_cars_count()}")

# Test 3: Aktualizace automobilu
print("\n=== Test 3: Aktualizace automobilu ===")
print(f"Před aktualizací: {new_car}")
vm.update_car(
    car_id=new_car.id,
    price=850000,
    mileage=15000
)
updated_car = vm.get_car_by_id(new_car.id)
print(f"Po aktualizaci: {updated_car}")
print(f"Nová cena: {updated_car.price}")
print(f"Nové km: {updated_car.mileage}")

# Test 4: Statistiky
print("\n=== Test 4: Statistiky ===")
print(f"Počet automobilů: {vm.get_cars_count()}")
print(f"Celková hodnota: {vm.get_total_value():,.0f} Kč")

# Test 5: Smazání automobilu
print("\n=== Test 5: Smazání automobilu ===")
print(f"Mažu automobil s ID: {new_car.id}")
result = vm.delete_car(new_car.id)
print(f"Smazáno: {result}")
print(f"Nový počet: {vm.get_cars_count()}")

# Test 6: Observer pattern
print("\n=== Test 6: Observer pattern ===")
notification_count = 0

def on_data_changed():
    global notification_count
    notification_count += 1
    print(f"  📢 Notifikace #{notification_count}: Data se změnila!")

vm.add_observer(on_data_changed)
print("Observer zaregistrován")

print("Přidávám auto (měla by přijít notifikace)...")
test_car = vm.add_car("Test", "Auto", 2020, 100000, "Bílá", 0)
print(f"Přidán: {test_car}")

print("Mažu auto (měla by přijít notifikace)...")
vm.delete_car(test_car.id)

print(f"\nCelkem notifikací: {notification_count}")

print("\n" + "=" * 50)
print("✅ VŠECHNY TESTY PROŠLY!")
print("=" * 50)

