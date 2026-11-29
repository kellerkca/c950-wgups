import DocumentReader

distance = DocumentReader.filereader("csv/distance.csv")
address = DocumentReader.filereader("csv/address.csv")
package = DocumentReader.filereader("csv/package.csv")

def extractLocationID(package_address, addressData):
    for row in addressData:
        if package_address == row[2]:
            return int(row[0])


def extractDistance(truckLocation, packageLocation):
    # Try the distance in the forward direction
    try:
        plot = distance[truckLocation][packageLocation]
    except IndexError:
        plot = ''
    # If empty or out of bounds, try the reverse direction
    if plot == '':
        plot = distance[packageLocation][truckLocation]

    miles = float(plot)

    return miles

def printList(distance):
    for row in distance:
        print(row)