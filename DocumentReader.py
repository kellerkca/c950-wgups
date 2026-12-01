import csv

def filereader(filename):

    # Opens the CSV file specified by the filename. The "with" statement automatically 
    # closes the file after the contents have been read.
    with open(filename) as csvfile:

        # Reads the CSV file and separates the data into rows and columns.
        file = csv.reader(csvfile)

        # Converts the CSV reader into a list so the data can be stored and accessed in memory.
        file = list(file)

    # Returns the list containing all rows from the CSV file.
    return file