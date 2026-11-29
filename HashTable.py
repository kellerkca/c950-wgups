class HashTable:
    def __init__(self, size=40):
        self.data_map = [None] * size

    def __hash(self, key):
        return key % len(self.data_map)

    def print_table(self):
        for i, val in enumerate(self.data_map):
            print(i, ", ", val)

    def get_package(self, key):
        key_hash = self.__hash(key)

        if self.data_map[key_hash] is not None:
            for pair in self.data_map[key_hash]:
                if pair[0] == key:
                    return pair[1]

        return None

    def insert(self, key, value):
        key_hash = self.__hash(key)
        key_value = [key, value]

        if self.data_map[key_hash] is None:
            self.data_map[key_hash] = [key_value]
            return True

        # Check if the key already exists
        for pair in self.data_map[key_hash]:
            if pair[0] == key:
                pair[1] = value
                return True

        # If no matching key exists, add it to the bucket
        self.data_map[key_hash].append(key_value)
        return True

    def remove(self, key):
        key_hash = self.__hash(key)

        if self.data_map[key_hash] is None:
            return False

        for i, pair in enumerate(self.data_map[key_hash]):
            if pair[0] == key:
                self.data_map[key_hash].pop(i)
                return True

        return False