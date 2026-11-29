class DeliveryTruck:
    def __init__(self, id, capacityLimit, speed, packages, mileage, address, depart):
        self.id = id
        self.capacityLimit = capacityLimit
        self.speed = speed
        self.packages = packages
        self.mileage = mileage
        self.address = int(address) # starting/current location by ID
        self.depart = depart # when truck leaves hub
        self.time = depart # current time for truck

    def __str__(self):
        return (
            f"{self.id}, {self.capacityLimit}, {self.speed}, "
            f"{self.packages}, {self.mileage}, {self.address}, "
            f"{self.depart}"
    )