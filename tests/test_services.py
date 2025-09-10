import pytest
from app.services.quote_factory import QuoteFactory
from app.services.dolar_quote_strategy import DolarQuoteStrategy
from app.services.euro_quote_strategy import EuroQuoteStrategy


def test_factory_creates_dolar_strategy():
    """
    Tests if the factory creates a DolarQuoteStrategy for 'dolar'.
    """
    strategy = QuoteFactory.create_strategy('dolar')
    assert isinstance(strategy, DolarQuoteStrategy)


def test_factory_creates_euro_strategy():
    """
    Tests if the factory creates a EuroQuoteStrategy for 'euro'.
    """
    strategy = QuoteFactory.create_strategy('euro')
    assert isinstance(strategy, EuroQuoteStrategy)


def test_factory_raises_error_for_unsupported_currency():
    """
    Tests if the factory raises a ValueError for an unsupported currency.
    """
    with pytest.raises(ValueError):
        QuoteFactory.create_strategy('unsupported')


def test_dolar_strategy_get_quote():
    """
    Tests the get_quote method of the DolarQuoteStrategy.
    """
    strategy = DolarQuoteStrategy()
    quote = strategy.get_quote()
    assert quote == {"moeda": "Dolar", "valor": 5.25}


def test_euro_strategy_get_quote():
    """
    Tests the get_quote method of the EuroQuoteStrategy.
    """
    strategy = EuroQuoteStrategy()
    quote = strategy.get_quote()
    assert quote == {"moeda": "Euro", "valor": 6.15}
