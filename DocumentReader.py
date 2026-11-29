import csv

def filereader(filename):
    with open(filename) as csvfile:
        file = csv.reader(csvfile)
        file = list(file)

    return file