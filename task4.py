import ifcopenshell

model = ifcopenshell.open("Example_1.ifc")

print(f"Схема IFC: {model.schema}")

storeys = model.by_type("IfcBuildingStorey")
print(f"Количество этажей: {len(storeys)}")

for s in storeys:
    name = getattr(s, "Name", "Без имени")
    elevation = getattr(s, "Elevation", None)
    print(f"Этаж: {name}, Elevation={elevation}")

print("\nTITLE window — Анализ этажей IFC-модели")
