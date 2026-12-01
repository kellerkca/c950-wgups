import DocumentReader

distance = DocumentReader.filereader("csv/distance.csv")
address = DocumentReader.filereader("csv/address.csv")
package = DocumentReader.filereader("csv/package.csv")

# Find the location ID that matches the package's delivery address
def extractLocationID(package_address, addressData):

    # Loop through each address in the address list
    for row in addressData:

        # Check if the package address matches the address in the CSV
        if package_address == row[2]:

            # Return the location ID as an integer
            return int(row[0])


# Find the distance between the truck's current location and the package
def extractDistance(truckLocation, packageLocation):

    # Try to find the distance using the truck location first
    try:
        plot = distance[truckLocation][packageLocation]
    except IndexError:
        # Set the distance to empty if the location is out of bounds
        plot = ''

    # If the distance is empty, check the opposite direction in the table
    if plot == '':
        plot = distance[packageLocation][truckLocation]

    # Convert the distance to a number so it can be used in calculations
    miles = float(plot)

    # Return the distance in miles
    return miles


# Print each row of the distance table
def printList(distance):

    # Loop through each row in the distance table
    for row in distance:

        # Print the current row
        print(row)