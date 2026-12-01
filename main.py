"""
Kevin Keller
Student ID: 012424999
C950 OA WGUPS
"""

from HashTable import HashTable
import Package
import DeliveryTruck
import datetime
import Distance
import DocumentReader
import os

# Set the starting time and read package information from the CSV file
currentTime = datetime.timedelta(hours=8)
packageCSV = DocumentReader.filereader("csv/package.csv")

# Create three delivery trucks with their assigned packages
# Each truck has a capacity of 16 packages and travels at 18 mph
firstDeliveryTruck = DeliveryTruck.DeliveryTruck(
    1, 16, 18, [1, 13, 14, 15, 16, 19, 20, 29, 30, 31, 34, 37, 40],
    0.0, 0, datetime.timedelta(hours=8)
)

secondDeliveryTruck = DeliveryTruck.DeliveryTruck(
    2, 16, 18, [2, 3, 8, 9, 10, 11, 12, 18, 21, 22, 24, 36, 38],
    0.0, 0, datetime.timedelta(hours=10, minutes=30)
)

thirdDeliveryTruck = DeliveryTruck.DeliveryTruck(
    3, 16, 18, [4, 5, 6, 7, 17, 23, 25, 26, 27, 28, 32, 33, 35, 39],
    0.0, 0, datetime.timedelta(hours=9, minutes=10)
)


# Create hash table and put Package objects into it
packageHT = HashTable()
packageData = Package.create_package_list(packageCSV, currentTime)

# Insert each package into the hash table using its ID as the key
for package in packageData:
    packageHT.insert(package.ID, package)


# Nearest Neighbor algorithm
def deliverPackage(deliveryTruck):
    deliveryList = []

    # Get the Package objects for the packages assigned to this truck
    for packageID in deliveryTruck.packages:
        package = packageHT.get_package(packageID)

        if package is not None:
            deliveryList.append(package)

    # Continue delivering packages until the truck's list is empty
    while len(deliveryList) > 0:

        closestPackage = None
        minDistance = float('inf')

        # Find the closest package to the truck's current location
        for package in deliveryList:

            distance = Distance.extractDistance(
                deliveryTruck.address,
                package.locationID
            )

            # Keep track of the package with the shortest distance
            if distance < minDistance:
                minDistance = distance
                closestPackage = package

        # Add the distance traveled to the truck's mileage
        deliveryTruck.mileage += minDistance

        # Calculate how long it takes to travel to the next package
        travelTime = datetime.timedelta(
            hours=minDistance / deliveryTruck.speed
        )

        # Update the truck's time and current location
        deliveryTruck.time += travelTime
        deliveryTruck.address = closestPackage.locationID

        # Update the package's departure and delivery times
        closestPackage.departure = deliveryTruck.depart
        closestPackage.delivered = deliveryTruck.time

        # Update the package's status based on the delivery time
        closestPackage.wheres_the_package(deliveryTruck.time)

        # Remove the delivered package from the list
        deliveryList.remove(closestPackage)

    # Return to hub after all packages have been delivered
    distanceToHub = Distance.extractDistance(deliveryTruck.address, 0)
    deliveryTruck.mileage += distanceToHub

    # Calculate the time it takes to return to the hub
    travelTime = datetime.timedelta(
        hours=distanceToHub / deliveryTruck.speed
    )

    # Update the truck's time and location after returning
    deliveryTruck.time += travelTime
    deliveryTruck.address = 0


# Clears terminal screen and displays each truck's mileage and total mileage
def displayMileage(firstDeliveryTruck, secondDeliveryTruck, thirdDeliveryTruck):
    os.system('cls')
    print("--- Delivery Truck Mileage ---")

    # Display the mileage for each truck
    print(f"First delivery truck total mileage: {firstDeliveryTruck.mileage:.1f}")
    print(f"Second delivery truck total mileage: {secondDeliveryTruck.mileage:.1f}")
    print(f"Third delivery truck total mileage: {thirdDeliveryTruck.mileage:.1f}")

    # Add all truck mileage together to get the total mileage
    totalMileage = (
        firstDeliveryTruck.mileage
        + secondDeliveryTruck.mileage
        + thirdDeliveryTruck.mileage
    )

    print(f"Total mileage equals: {totalMileage:.1f}")


# Display information for every package in the program
def displayAllPackages():
    os.system('cls')
    print("--- All Package Information ---")

    # Loop through the package list and print each package's information
    for package in packageData:
        print(
            f"Package ID: {package.ID}"
            f"\nAddress: {package.address} | City: {package.city} | State: {package.state} | Zip: {package.zip}"
            f"\nWeight: {package.weight}| Location ID: {package.locationID} | Status: {package.status}"
            f"\nLoaded Time: {package.departure}"
            f"\nDelivered Time: {package.delivered}"
            f"\nDeadline: {package.deadline}\n"
        )


# Update package information for delayed packages and Package 9
def updatePackages():
    delayedPackages = [6, 25, 28, 32]
    delayedUntil = datetime.timedelta(hours=9, minutes=5)

    # Update delayed package information
    for packageID in delayedPackages:
        package = packageHT.get_package(packageID)

        # Set the time when the delayed package becomes available
        if package is not None:
            package.delayedUntil = delayedUntil

    # Update Package 9's incorrect address
    package9 = packageHT.get_package(9)

    if package9 is not None:

        # Save original address information so it can be displayed before correction
        package9.originalAddress = package9.address
        package9.originalCity = package9.city
        package9.originalZip = package9.zip
        package9.originalLocationID = package9.locationID

        # Store the time when the address correction becomes available
        package9.addressCorrectionTime = datetime.timedelta(
            hours=10, minutes=20
        )

        # Update the package to its corrected delivery address
        package9.address = "410 S State St"
        package9.city = "Salt Lake City"
        package9.state = "UT"
        package9.zip = "84111"
        package9.locationID = 19

        # Update the hash table with the corrected Package object
        packageHT.insert(9, package9)


# Display package statuses at a time selected by the user
def timeFunction(checkTime):

    print("--- Package Status at Selected Time ---")

    # Create a list containing all three trucks
    trucks = [
        firstDeliveryTruck,
        secondDeliveryTruck,
        thirdDeliveryTruck
    ]

    # Set the delay and address correction times
    delayedPackages = [6, 25, 28, 32]
    delayedUntil = datetime.timedelta(hours=9, minutes=5)
    addressCorrectionTime = datetime.timedelta(hours=10, minutes=20)

    # Loop through each truck
    for truck in trucks:
        print(f"\n--- Delivery Truck {truck.id} ---")

        # Check each package assigned to the truck
        for packageID in truck.packages:
            package = packageHT.get_package(packageID)

            # Skip the package if it was not found in the hash table
            if package is None:
                continue

            # Start with the package's current address information
            address = package.address
            city = package.city
            zipCode = package.zip
            locationID = package.locationID

            # Show Package 9's old address before 10:20 AM
            if package.ID == 9 and checkTime < addressCorrectionTime:
                address = package.originalAddress
                city = package.originalCity
                zipCode = package.originalZip
                locationID = package.originalLocationID

            # Determine the package status at the selected time
            if package.ID == 9 and checkTime < addressCorrectionTime:
                status = "Delayed"

            # Check if the package is still waiting for its delayed arrival
            elif package.ID in delayedPackages and checkTime < delayedUntil:
                status = "Delayed"

            # Check if the package has been delivered by the selected time
            elif package.delivered is not None and checkTime >= package.delivered:
                status = f"Delivered at {package.delivered}"

            # Check if the truck has departed with the package
            elif package.departure is not None and checkTime >= package.departure:
                status = f"En route - Departed at {package.departure}"

            # If none of the conditions above apply, the package is at the hub
            else:
                status = "At Hub"

            # Display the package's information and status
            print(
                f"Package ID: {package.ID} | "
                f"Address: {address} | "
                f"City: {city} | "
                f"Zip: {zipCode} | "
                f"Location ID: {locationID} | "
                f"Status: {status}"
            )


# Display the main menu and allow the user to select an option
def mainMenu():
    os.system('cls')
    print("Welcome to WGUPS Delivery Services")
    print("Please select from the menu:")
    print("   1 - Mileage from Delivery Truck")
    print("   2 - Look up single package")
    print("   3 - List of all packages")
    print("   4 - Search for packages by time")
    print("   0 - Exit\n")

    # Get the user's menu selection
    selection = int(input("Please select from our options: "))

    # Run the selected menu option
    match selection:
        case 1:
            # Display mileage for each truck and the combined mileage
            displayMileage(firstDeliveryTruck, secondDeliveryTruck, thirdDeliveryTruck)
            print("")

            # Ask if the user wants to return to the main menu
            choice = input("Y/N to main menu: ")
            if choice.upper() == 'Y':
                mainMenu()
            else:
                exit()

        case 2:
            # Ask the user which package they want to look up
            os.system('cls')
            packageInfo = int(input("Please enter package number: "))

            # Make sure the package number is within the valid range
            if 1 <= packageInfo <= 40:
                package = packageHT.get_package(packageInfo)
                os.system('cls')

                # Display the selected package's information
                print(f"--- Package {package.ID} ---")
                print(f"Address: {package.address}")
                print(f"City: {package.city}")
                print(f"Zip Code: {package.zip}")
                print(f"Deadline: {package.deadline}")
                print(f"Weight: {package.weight}")
                print(f"Status: {package.status}")
                print(f"Departure: {package.departure}")
                print(f"Delivered: {package.delivered}")

                # Ask if the user wants to return to the main menu
                choice = input("\nY/N to main menu: ")
                if choice.upper() == 'Y':
                    mainMenu()
                else:
                    exit()
            else:
                # Exit if an invalid package number was entered
                print("Invalid choice")
                exit()

        case 3:
            # Display all package information
            displayAllPackages()

            # Ask if the user wants to return to the main menu
            choice = input("Y/N to main menu: ")
            if choice.upper() == 'Y':
                mainMenu()
            else:
                exit()

        case 4:
            # Ask the user for a time to check package statuses
            os.system('cls')

            timeInput = input("Please enter time (HH:MM): ")

            # Convert the entered time into a datetime object
            parsedTime = datetime.datetime.strptime(timeInput, "%H:%M")

            # Convert the time into a timedelta for comparison
            checkTime = datetime.timedelta(
                hours=parsedTime.hour,
                minutes=parsedTime.minute
            )

            # Display package statuses at the selected time
            timeFunction(checkTime)

            # Ask if the user wants to return to the main menu
            choice = input("\nY/N to main menu: ")
            if choice.upper() == 'Y':
                mainMenu()
            else:
                exit()

        case 0:
            # Exit the program
            exit()


# Apply package delays and correct Package 9's address
updatePackages()

# Start delivering packages with Truck 1
deliverPackage(firstDeliveryTruck)

# Start delivering packages with Truck 3
deliverPackage(thirdDeliveryTruck)

# Truck 2 cannot leave until Truck 1 or Truck 3 finishes
secondDeliveryTruck.depart = max(
    datetime.timedelta(hours=10, minutes=30),
    min(firstDeliveryTruck.time, thirdDeliveryTruck.time)
)

# Deliver packages with Truck 2
deliverPackage(secondDeliveryTruck)


# Start the program by displaying the main menu
class Main:
    mainMenu()