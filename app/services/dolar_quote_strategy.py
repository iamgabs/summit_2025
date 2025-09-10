from app.core.quote_strategy import QuoteStrategy


class DolarQuoteStrategy(QuoteStrategy):
    """
    Concrete strategy for fetching the Dolar quote.
    """

    def get_quote(self) -> dict:
        """
        Returns a mock Dolar quote.

        In a real-world scenario, this method would fetch the data
        from an external API.
        """
        return {"moeda": "Dolar", "valor": 5.25}
