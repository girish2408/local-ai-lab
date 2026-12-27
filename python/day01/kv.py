# A key-value store is a locker room:
#   key   = the locker number   (example: "name")
#   value = what is inside it   (example: "Girish")


class KVStore:
    # A class is a blueprint. KVStore() builds one new locker room from it.

    def __init__(self):
        # Runs by itself every time you write KVStore().
        # self      = this one locker room, not any other one
        # self.data = a dictionary, Python's built-in key -> value table
        # {}        = it starts empty
        self.data = {}

    def set(self, key, value):
        # JOB: put value in the locker called key.
        # If the locker already has something, replace it.
        # Example: set("name", "Girish")  ->  self.data is {"name": "Girish"}
        #
        # HINT: a dictionary called ages stores a value like this:
        #       ages["Sara"] = 30
        self.data[key] = value
        # pass  # "pass" means "do nothing yet". Replace it with 1 line.

    def get(self, key):
        # JOB: give back what is in the locker.
        # If there is no such locker, give back None (Python's "nothing").
        #
        # HINT: ages["Tom"] crashes if Tom is missing.
        #       ages.get("Tom") gives None instead.
        # Remember the word "return", or the caller receives nothing.
        return self.data.get(key)
        # pass  # Replace with 1 line.

    def delete(self, key):
        # JOB: empty the locker and say whether there was anything to empty.
        #   key exists  -> remove it, then return True
        #   key missing -> return False
        #
        # HINT: "Sara" in ages   asks: is Sara there? (True or False)
        #       del ages["Sara"] removes her
        if key in self.data:
            del self.data[key]
            return True
        return False
        # pass  # Replace with about 4 lines, using if.