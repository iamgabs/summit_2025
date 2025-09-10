from app.core.quote_strategy import QuoteStrategy


class EuroQuoteStrategy(QuoteStrategy):
    """
    Concrete strategy for fetching the Euro quote.
    """

    def get_quote(self) -> dict:
        """
        Returns a mock Euro quote.

        In a real-world scenario, this method would fetch the data
        from an external API.
        """
        return {"moeda": "Euro", "valor": 6.15}
