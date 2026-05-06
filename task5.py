import ifcopenshell

model = ifcopenshell.open("Example_1.ifc")
doors = model.by_type("IfcDoor")

min_width = 0.8

narrow_doors = []

for door in doors:
    name = getattr(door, "Name", "unnamed")
    width = getattr(door, "OverallWidth", None)
    height = getattr(door, "OverallHeight", None)

    if width is not None and width < min_width:
        narrow_doors.append((name, width, height))

if narrow_doors:
    print("Найдены узкие двери (< {:.2f} м):".format(min_width))
    for name, w, h in narrow_doors:
        w_round = round(w, 3) if w else None
        h_round = round(h, 3) if h else None
        print(f"  {name}: ширина = {w_round}, высота = {h_round}")
    print(f"Всего узких дверей: {len(narrow_doors)}")
else:
    print("Узких дверей не обнаружено")
