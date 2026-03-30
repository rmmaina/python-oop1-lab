class Coffee:
    VALID_SIZES = ["Small", "Medium", "Large"]

    def __init__(self, size, price):
        # Validate size
        if size in Coffee.VALID_SIZES:
            self._size = size
        else:
            print("size must be Small, Medium, or Large")
            self._size = "Medium"  # default size

        self.price = price

    # Property for size
    @property
    def size(self):
        return self._size

    @size.setter
    def size(self, value):
        if value in Coffee.VALID_SIZES:
            self._size = value
        else:
            print("size must be Small, Medium, or Large")

    # Method to tip
    def tip(self):
        print("This coffee is great, here’s a tip!")
        self.price += 1