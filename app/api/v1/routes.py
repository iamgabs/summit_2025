from flask import Blueprint
from flask_restx import Api, Resource, fields
from app.services.quote_factory import QuoteFactory

# Create a Blueprint for API v1
blueprint = Blueprint('api_v1', __name__, url_prefix='/api/v1')
api = Api(blueprint, version='1.0', title='Cotações API',
          description='API para cotação de moedas')

# Define the namespace for the quotes
ns_cotacao = api.namespace('cotacao', description='Operações de cotação')

# Define the data model for the quote response
quote_model = api.model('Quote', {
    'moeda': fields.String(readonly=True, description='Nome da moeda'),
    'valor': fields.Float(readonly=True, description='Valor da cotação em BRL'),
})


@ns_cotacao.route('/dolar')
class DolarQuote(Resource):
    @ns_cotacao.doc('get_dolar_quote')
    @ns_cotacao.marshal_with(quote_model)
    def get(self):
        """
        Busca a cotação atual do Dólar.
        """
        strategy = QuoteFactory.create_strategy('dolar')
        return strategy.get_quote()


@ns_cotacao.route('/euro')
class EuroQuote(Resource):
    @ns_cotacao.doc('get_euro_quote')
    @ns_cotacao.marshal_with(quote_model)
    def get(self):
        """
        Busca a cotação atual do Euro.
        """
        strategy = QuoteFactory.create_strategy('euro')
        return strategy.get_quote()
