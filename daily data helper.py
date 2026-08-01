class DailyDataHelper:
    def __init__(self, user="Guest"):
        self.user = user
        self.data = ["Workout", "Read Book", "Code Python"]
        print(f"Start: Helper ready for {self.user}")

    def search(self, target):
        print(f"\nSearching for '{target}':")
        # enumerate() tracks both the index number and the data value
        for index, value in enumerate(self.data):
            if target.lower() in value.lower():
                print(f" Found at Index {index}: {value}")

    def __del__(self):
        print(f"End: Object for {self.user} destroyed")

# --- Test the Code ---
helper = DailyDataHelper("Alex")
helper.search("Python")
del helper  # Manually triggers the destructor
