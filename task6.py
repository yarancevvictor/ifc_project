import ifcopenshell

model = ifcopenshell.open("Example_1.ifc")
walls = model.by_type("IfcWall")

if not walls:
    print("Нет стен для изменения")
    exit()

first_wall = walls[0]

print("ДО ИЗМЕНЕНИЯ:")
print(f"  Name: {getattr(first_wall, 'Name', None)}")
print(f"  ObjectType: {getattr(first_wall, 'ObjectType', None)}")

old_name = getattr(first_wall, "Name", "wall")
setattr(first_wall, "Name", f"MODIFIED_{old_name}")

import ifcopenshell.util.element
psets = ifcopenshell.util.element.get_psets(first_wall)

if "Pset_WallCommon" in psets:
    for rel in first_wall.IsDefinedBy:
        if rel.is_a("IfcRelDefinesByProperties"):
            pset = rel.RelatingPropertyDefinition
            if pset.is_a("IfcPropertySet") and getattr(pset, "Name", "") == "Pset_WallCommon":
                for prop in pset.HasProperties:
                    if getattr(prop, "Name", "") == "IsExternal":
                        prop.NominalValue = "TRUE"
                        print("  IsExternal изменён на TRUE")
                break

output_path = "Example_1_modified.ifc"
model.write(output_path)
print(f"\nМодель сохранена как: {output_path}")
