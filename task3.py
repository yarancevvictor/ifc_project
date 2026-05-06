import ifcopenshell
import ifcopenshell.util.element

model = ifcopenshell.open("Example_1.ifc")
walls = model.by_type("IfcWall")
first_wall = walls[0]

psets = ifcopenshell.util.element.get_psets(first_wall)

print("Словарь наборов свойств:")
print(psets)

for pset_name, props in psets.items():
    print(f"\nPset: {pset_name}")
    for prop_name, value in props.items():
        print(f"  {prop_name}: {value}")
