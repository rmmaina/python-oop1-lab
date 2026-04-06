class Coffee:
    """
    Coffee class represents a coffee item in the bookstore.
    """

    def __init__(self, size, price):
        """
        Initialize coffee with size and price.
        """
        self.size = size  # uses setter
        self.price = price

    @property
    def size(self):
        return self._size

    @size.setter
    def size(self, value):
        """
        Ensure size is Small, Medium, or Large.
        """
        if value not in ["Small", "Medium", "Large"]:
            print("size must be Small, Medium, or Large")
            self._size = None
        else:
            self._size = value

    def tip(self):
        """
        Add a tip to the coffee.
        """
        print("This coffee is great, here’s a tip!")
        self.price += 1
        