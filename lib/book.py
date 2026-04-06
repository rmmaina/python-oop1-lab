class Book:
    """
    Book class represents a readable book in the bookstore.
    """

    def __init__(self, title, page_count):
        """
        Initialize book with title and page_count.
        """
        self.title = title
        self.page_count = page_count  # uses setter

    @property
    def page_count(self):
        return self._page_count

    @page_count.setter
    def page_count(self, value):
        """
        Ensure page_count is an integer.
        """
        if not isinstance(value, int):
            print("page_count must be an integer")
            self._page_count = 0
        else:
            self._page_count = value

    def turn_page(self):
        """
        Simulate turning a page.
        """
        print("Flipping the page...wow, you read fast!")