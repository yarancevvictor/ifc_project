import ifcopenshell

filepath = "Example_1.ifc"
model = ifcopenshell.open(filepath)

walls = model.by_type("IfcWall")
print(f"Количество стен: {len(walls)}")

if walls:
    first = walls[0]
    print(f"GlobalId: {first.GlobalId}")
    print(f"Name: {getattr(first, 'Name', '—')}")
    print(f"ObjectType: {getattr(first, 'ObjectType', '—')}")
else:
    print("Стены отсутствуют")
