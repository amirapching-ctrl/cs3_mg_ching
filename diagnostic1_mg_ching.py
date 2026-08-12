def calculate_space_weight(earth_weight, destination):
    if destination == "mars":
        return float(earth_weight) * 0.38
    elif destination == "jupiter":
        return float(earth_weight) * 2.34
    elif destination == "moon":
        return float(earth_weight) * 0.16
    else: print("not within the list of planets")
earth_weight = input("Weight: ")
destination = input("Destination: ")
print(calculate_space_weight(earth_weight, destination))