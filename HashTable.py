class HashTable:
    # Initializes the hash table with a default size of 40.
    # Each index in the list will either be empty (None)
    # or contain a list of key-value pairs.
    def __init__(self, size=40):
        self.data_map = [None] * size

    # Converts the key into an index in the hash table.
    # The modulo operator (%) keeps the index within
    # the size of the table.
    def __hash(self, key):
        return key % len(self.data_map)

    # Prints each index in the hash table and its contents.
    # Empty indexes will display as None.
    def print_table(self):
        for i, val in enumerate(self.data_map):
            print(i, ", ", val)

    # Searches the hash table for a package using its ID.
    # Returns the package object if the key is found.
    # Returns None if the key does not exist.
    def get_package(self, key):
        # Calculate which index the key belongs to.
        key_hash = self.__hash(key)

        # Check if the index contains any key-value pairs.
        if self.data_map[key_hash] is not None:

            # Search through the pairs stored at this index.
            # This also handles collisions where multiple
            # keys are assigned to the same index.
            for pair in self.data_map[key_hash]:

                # Compare the stored key to the requested key.
                if pair[0] == key:

                    # Return the value associated with the key.
                    return pair[1]

        # Return None if the key was not found.
        return None

    # Adds a key-value pair to the hash table.
    # If the key already exists, its value is updated.
    def insert(self, key, value):

        # Calculate the index where the key will be stored.
        key_hash = self.__hash(key)

        # Create a list containing the key and its value.
        key_value = [key, value]

        # If the index is empty, create a bucket
        # and store the key-value pair inside it.
        if self.data_map[key_hash] is None:
            self.data_map[key_hash] = [key_value]
            return True

        # Check if the key already exists in this bucket.
        # If it does, update the existing value instead
        # of creating a duplicate key.
        for pair in self.data_map[key_hash]:
            if pair[0] == key:
                pair[1] = value
                return True

        # If the key does not already exist, add it
        # to the bucket. This handles hash collisions.
        self.data_map[key_hash].append(key_value)
        return True

    # Removes a key-value pair from the hash table
    # using the key provided.
    def remove(self, key):

        # Calculate the index where the key is stored.
        key_hash = self.__hash(key)

        # If the index is empty, the key cannot be found.
        if self.data_map[key_hash] is None:
            return False

        # Search through the bucket for the matching key.
        for i, pair in enumerate(self.data_map[key_hash]):

            # If the key matches, remove that pair.
            if pair[0] == key:
                self.data_map[key_hash].pop(i)
                return True

        # Return False if the key was not found.
        return False