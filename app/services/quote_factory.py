from app.core.quote_strategy import QuoteStrategy
from app.services.dolar_quote_strategy import DolarQuoteStrategy
from app.services.euro_quote_strategy import EuroQuoteStrategy


class QuoteFactory:
    """
    Factory for creating currency quote strategies.
    """

    _strategies = {
        "dolar": DolarQuoteStrategy,
        "euro": EuroQuoteStrategy,
    }

    @staticmethod
    def create_strategy(currency: str) -> QuoteStrategy:
        """
        Creates a quote strategy for the given currency.

        :param currency: The desired currency (e.g., 'dolar', 'euro').
        :return: An instance of a QuoteStrategy.
        :raises ValueError: If the currency is not supported.
        """
        strategy = QuoteFactory._strategies.get(currency.lower())
        if not strategy:
            raise ValueError(f"Unsupported currency: {currency}")
        return strategy()
