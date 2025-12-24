from abc import ABC, abstractmethod

class Page(ABC):
    """An abstract class for all pages to inherit from."""

    def __init__(self):
        """ A constructor for the Page class.
        """ 
        pass

    @abstractmethod
    def renderPage(self):
        """
        Abstract method to render out the page contents.
        """
        pass
