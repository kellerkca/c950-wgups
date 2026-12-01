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

    # Determines where the package is located
    def wheres_the_package(self, current_time):

        # Check if the package has been delivered
        if self.delivered is not None and current_time >= self.delivered:
            self.status = "Delivered"

        # Check if the truck has left with the package
        elif self.departure is not None and current_time >= self.departure:
            self.status = "En route"

        # If the package has not left the hub, it is still at the hub
        else:
            self.status = "At Hub"


# Create Package objects from the package CSV data
def create_package_list(packageData, currentTime):
    packages = []

    # Loop through each package in the CSV file
    for package in packageData:

        # Get the package information from each column
        p_id = int(package[0])
        p_address = package[1]
        p_city = package[2]
        p_state = package[3]
        p_zip = package[4]
        p_deadline = package[5]
        p_weight = package[6]
        p_status = package[7]

        # Find the location ID using the package address
        p_locationID = Distance.extractLocationID(p_address, Distance.address)

        # Create a new Package object using the package information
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

        # Set the package status based on the current time
        new_package.wheres_the_package(currentTime)

        # Add the new package to the list
        packages.append(new_package)

    # Return the list of Package objects
    return packages


# Update a package's address and ZIP code
def updatePackageAddress(packageData, packageID, newAddress, newZip):

    # Search through the package list
    for package in packageData:

        # Find the package that matches the requested ID
        if package.ID == packageID:

            # Update the package's address and ZIP code
            package.address = newAddress
            package.zip = newZip

            # Find the location ID for the new address
            package.locationID = Distance.extractLocationID(
                newAddress,
                Distance.address
            )

            # Return True if the package was updated
            return True

    # Return False if the package ID was not found
    return False