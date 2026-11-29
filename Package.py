import Distance

class Package:
    def __init__(self, ID, address, city, state, zip, deadline, weight, status, locationID):
        self.ID = ID
        self.address = address
        self.city = city
        self.state = state
        self.zip = zip
        self.deadline = deadline
        self.weight = weight
        self.status = status
        self.locationID = locationID
        self.departure = None
        self.delivered = None

    def __str__(self):
       return (f"{self.ID}, {self.address}, {self.city}, {self.zip}, {self.deadline}, {self.weight}, {self.status}, {self.departure}, {self.delivered}")

    def wheres_the_package(self, current_time):
        if self.delivered is not None and current_time >= self.delivered:
            self.status = "Delivered"
        elif self.departure is not None and current_time >= self.departure:
            self.status = "En route"
        else:
            self.status = "At Hub"

def create_package_list(packageData, currentTime):
    packages = []

    for package in packageData:
        p_id = int(package[0])
        p_address = package[1]
        p_city = package[2]
        p_state = package[3]
        p_zip = package[4]
        p_deadline = package[5]
        p_weight = package[6]
        p_status = package[7]

        # Find the location ID using the address
        p_locationID = Distance.extractLocationID(p_address, Distance.address)

        new_package = Package(
            p_id,
            p_address,
            p_city,
            p_state,
            p_zip,
            p_deadline,
            p_weight,
            p_status,
            p_locationID
        )

        new_package.wheres_the_package(currentTime)
        packages.append(new_package)

    return packages

def updatePackageAddress(packageData, packageID, newAddress, newZip):
    for package in packageData:
        if package.ID == packageID:
            package.address = newAddress
            package.zip = newZip

            package.locationID = Distance.extractLocationID(
                newAddress,
                Distance.address
            )

            return True

    return False