class HashTable:
    def __init__(self):
        # Stores hash_value -> {key: value} buckets
        self.collection = {}

    def hash(self, string):
        # Sum the Unicode code points of each character
        sum = 0
        for char in string:
            sum += ord(char)
        return sum

    def add(self, key, value):
        hash_value = self.hash(key)
        # Handle collisions by storing matching hashes in the same nested dict
        if hash_value in self.collection:
            self.collection[hash_value][key] = value
        else:
            self.collection[hash_value] = {key: value}

    def remove(self, key):
        hash_value = self.hash(key)
        # Verify both the hash bucket and the specific key exist before deleting
        if hash_value in self.collection:
            if key in self.collection[hash_value]:
                del self.collection[hash_value][key]
            return
    
    def lookup(self, key):
        hash_value = self.hash(key)
        # Jump directly to the hash bucket for O(1) average lookup
        if hash_value in self.collection:
            if key in self.collection[hash_value]:
                return self.collection[hash_value][key]
        return None