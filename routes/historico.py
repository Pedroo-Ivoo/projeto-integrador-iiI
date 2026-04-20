from flask import Blueprint, jsonify, request
from services.historico_service import lista_historico

historico_bp = Blueprint('historico', __name__, url_prefix='/historico')

@historico_bp.route('/', methods=['GET'])
def get_historico():
    resultado, status = lista_historico()
    return jsonify(resultado), status