from abc import ABC, abstractmethod


class QuoteStrategy(ABC):
    """
    Abstract base class for currency quotation strategies.
    """

    @abstractmethod
    def get_quote(self) -> dict:
        """
        Returns the currency quote.

        :return: A dictionary containing the currency quote.
        """
        pass
