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

currentTime = datetime.timedelta(hours=8)
packageCSV = DocumentReader.filereader("csv/package.csv")

# Create three delivery trucks
firstDeliveryTruck = DeliveryTruck.DeliveryTruck(
    1, 16, 18, [1, 13, 14, 15, 16, 20, 29, 30, 31, 34, 37, 40], 0.0, 0, datetime.timedelta(hours=8)
)
secondDeliveryTruck = DeliveryTruck.DeliveryTruck(
    2, 16, 18, [3, 9, 12, 17, 18, 19, 21, 22, 23, 24, 26, 27, 35, 36, 38, 39], 0.0, 0, datetime.timedelta(hours=10, minutes=30)
)
thirdDeliveryTruck = DeliveryTruck.DeliveryTruck(
    3, 16, 18, [2, 4, 5, 6, 7, 8, 10, 11, 25, 28, 32, 33], 0.0, 0, datetime.timedelta(hours=9, minutes=10)
)


# Create hash table and put Package objects into it
packageHT = HashTable()
packageData = Package.create_package_list(packageCSV, currentTime)

for package in packageData:
    packageHT.insert(package.ID, package)

# Nearest Neighbor algorithm
def deliverPackage(deliveryTruck):
    deliveryList = []

    for packageID in deliveryTruck.packages:
        package = packageHT.get_package(packageID)

        if package is not None:
            deliveryList.append(package)

    while len(deliveryList) > 0:

        closestPackage = None
        minDistance = float('inf')

        for package in deliveryList:

            distance = Distance.extractDistance(
                deliveryTruck.address,
                package.locationID
            )

            if distance < minDistance:
                minDistance = distance
                closestPackage = package

        deliveryTruck.mileage += minDistance

        travelTime = datetime.timedelta(
            hours=minDistance / deliveryTruck.speed
        )

        deliveryTruck.time += travelTime
        deliveryTruck.address = closestPackage.locationID
        closestPackage.departure = deliveryTruck.depart
        closestPackage.delivered = deliveryTruck.time
        closestPackage.wheres_the_package(deliveryTruck.time)

        deliveryList.remove(closestPackage)

    # Return to hub
    distanceToHub = Distance.extractDistance(deliveryTruck.address, 0)
    deliveryTruck.mileage += distanceToHub
    travelTime = datetime.timedelta(
        hours=distanceToHub / deliveryTruck.speed
    )
    deliveryTruck.time += travelTime
    deliveryTruck.address = 0


# Clears terminal screen and list each truck's mileage and total mileage
def displayMileage(firstDeliveryTruck, secondDeliveryTruck, thirdDeliveryTruck):
    os.system('cls')
    print("--- Delivery Truck Mileage ---")
    print(f"First delivery truck total mileage: {firstDeliveryTruck.mileage:.1f}")
    print(f"Second delivery truck total mileage: {secondDeliveryTruck.mileage:.1f}")
    print(f"Third delivery truck total mileage: {thirdDeliveryTruck.mileage:.1f}")
    totalMileage = firstDeliveryTruck.mileage + secondDeliveryTruck.mileage + thirdDeliveryTruck.mileage
    print(f"Total mileage equals: {totalMileage:.1f}")

def displayAllPackages():
    os.system('cls')
    print("--- All Package Information ---")
    for package in packageData:
        print(
            f"Package ID: {package.ID}"
            f"\nAddress: {package.address} | City: {package.city} | State: {package.state} | Zip: {package.zip}"
            f"\nDeadline: {package.deadline} | Weight: {package.weight}| Location ID: {package.locationID}"
            f"\nStatus: {package.status}"
            f"\nLoaded Time: {package.departure}"
            f"\nDelivered Time: {package.delivered}\n"
        )

def updatePackages():
    delayedPackages = [6, 25, 28, 32]
    delayedUntil = datetime.timedelta(hours=9, minutes=5)

    # Update delayed package information
    for packageID in delayedPackages:
        package = packageHT.get_package(packageID)

        if package is not None:
            package.delayedUntil = delayedUntil

    # Update Package 9's incorrect address
    package9 = packageHT.get_package(9)

    if package9 is not None:

        # Save original address information
        package9.originalAddress = package9.address
        package9.originalCity = package9.city
        package9.originalZip = package9.zip
        package9.originalLocationID = package9.locationID

        # Store correction time
        package9.addressCorrectionTime = datetime.timedelta(
            hours=10, minutes=20
        )

        # Update its actual destination for the delivery simulation
        package9.address = "410 S State St"
        package9.city = "Salt Lake City"
        package9.state = "UT"
        package9.zip = "84111"
        package9.locationID = 19

        # Update hash table with corrected Package object
        packageHT.insert(9, package9)

def timeFunction(checkTime):

    print("--- Package Status at Selected Time ---")

    trucks = [
        firstDeliveryTruck,
        secondDeliveryTruck,
        thirdDeliveryTruck
    ]

    delayedPackages = [6, 25, 28, 32]
    delayedUntil = datetime.timedelta(hours=9, minutes=5)

    addressCorrectionTime = datetime.timedelta(hours=10, minutes=20)

    for truck in trucks:
        print(f"\n--- Delivery Truck {truck.id} ---")

        for packageID in truck.packages:
            package = packageHT.get_package(packageID)

            if package is None:
                continue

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

            # Determine status
            if package.ID == 9 and checkTime < addressCorrectionTime:
                status = "Delayed"

            elif package.ID in delayedPackages and checkTime < delayedUntil:
                status = "Delayed"

            elif package.delivered is not None and checkTime >= package.delivered:
                status = f"Delivered at {package.delivered}"

            elif package.departure is not None and checkTime >= package.departure:
                status = f"En route - Departed at {package.departure}"

            else:
                status = "At Hub"

            print(
                f"Package ID: {package.ID} | "
                f"Address: {address} | "
                f"City: {city} | "
                f"Zip: {zipCode} | "
                f"Location ID: {locationID} | "
                f"Status: {status}"
            )

def mainMenu():
    os.system('cls')
    print("Welcome to WGUPS Delivery Services")
    print("Please select from the menu:")
    print("   1 - Mileage from Delivery Truck")
    print("   2 - Look up single package")
    print("   3 - List of all packages")
    print("   4 - Search for packages by time")
    print("   0 - Exit\n")

    selection = int(input("Please select from our options: "))
    match selection:
        case 1:
            displayMileage(firstDeliveryTruck, secondDeliveryTruck, thirdDeliveryTruck)
            print("")
            choice = input("Y/N to main menu: ")
            if choice.upper() == 'Y':
                mainMenu()
            else: 
                exit()

        case 2:
            os.system('cls')
            packageInfo = int(input("Please enter package number: "))
            if 1 <= packageInfo <= 40:
                package = packageHT.get_package(packageInfo)
                os.system('cls')
                print(f"--- Package {package.ID} ---")
                print(f"Address: {package.address}")
                print(f"City: {package.city}")
                print(f"Zip Code: {package.zip}")
                print(f"Deadline: {package.deadline}")
                print(f"Weight: {package.weight}")
                print(f"Status: {package.status}")
                print(f"Departure: {package.departure}")
                print(f"Delivered: {package.delivered}")
                
                choice = input("\nY/N to main menu: ")
                if choice.upper() == 'Y':
                    mainMenu()
                else: 
                    exit()
            else:
                print("Invalid choice")
                exit()
                
        case 3:
            displayAllPackages()

            choice = input("Y/N to main menu: ")
            if choice.upper() == 'Y':
                mainMenu()
            else: 
                exit()

        
        case 4:
            os.system('cls')
        
            timeInput = input("Please enter time (HH:MM): ")
        
            parsedTime = datetime.datetime.strptime(timeInput, "%H:%M")
        
            checkTime = datetime.timedelta(
                hours=parsedTime.hour,
                minutes=parsedTime.minute
            )

            timeFunction(checkTime)
            choice = input("\nY/N to main menu: ")
            if choice.upper() == 'Y':
                mainMenu()
            else: 
                exit()

        case 0:
            exit() 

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

class Main:
    mainMenu()
