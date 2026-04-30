class Vehicle:
    def __init__(self, id, mod, yr):
        self.vID = id
        self.model = mod
        self.year = yr

    def __str__(self):
        return f"{self.model} ({self.year})"

    def __eq__(self, other):
        return self.vID == other.vID

    def is_new(self, n):
        if 2026 - n <= self.year:
            return True
        else:
            return False

class Car(Vehicle):
    def __init__(self, id, mod, yr, fuel, door):
        super().__init__(id,mod,yr)
        self.fuel_type = fuel
        self.doors = door

    def __str__(self):
        return f"{self.model} ({self.year} - {self.fuel_type}, {self.doors})"

class Truck(Vehicle):
    def __init__(self, id, mod, yr, maxload, axle):
        super().__init__(id, mod, yr)
        self.maxload = maxload
        self.axles = axle

    def __str__(self):
        return f"{self.model} ({self.year} - {self.maxload}, {self.axles})"

class Motorcycle(Vehicle):
    def __init__(self, id, mod, yr, engine, type):
        super().__init__(id, mod, yr)
        self.engine_cc = engine
        self.type = type

    def __str__(self):
        return f"{self.model} ({self.year} - {self.engine_cc}, {self.type})"

def save_fleet_to_file(vehicles, filename):
    fil = open(filename, "a")
    for v in vehicles:
        fil.write(v)
    fil.close()

def load_fleet_from_file(filename):
    fleet = []

    with open(filename, 'r') as fil:
        for line in fil:
            parts = line.strip().split(',')

            if not parts:
                continue

            v_type = parts[0]

            if v_type == "Car":
                obj = Car(parts[1], parts[2], int(parts[3]), parts[4], int(parts[5]))
                fleet.append(obj)

            elif v_type == "Truck":
                obj = Truck(parts[1], parts[2], int(parts[3]), parts[4], int(parts[5]))
                fleet.append(obj)

            elif v_type == "Motorcycle":
                obj = Motorcycle(parts[1], parts[2], int(parts[3]), parts[4], parts[5])
                fleet.append(obj)

    return fleet

c1 = Car("Car", "Tesla", 2005, "Electric")
c2 = Car("Car", "Honda", 2023, "Petrol")
t1 = Truck("Truck", "Hyundai", 2020, 1500, 4)
t2 = Truck("Truck", "Volkswagen", 2026, 3000, 8)
m1 = Motorcycle("Motorcycle", "Yamaha", 1990, 100, "Fast")
m2 = Motorcycle("Motorcycle", "Yamaha", 2010, 200, "OffRoad")

veh = []
veh.append(c1)
veh.append(c2)
veh.append(m1)
veh.append(m2)
veh.append(t1)
veh.append(t2)

save_fleet_to_file(veh, "fleet.txt")
load_fleet_from_file("fleet.txt")

fil = open("fleet.txt")
for k in fil:
    print(k)
fil.close()












