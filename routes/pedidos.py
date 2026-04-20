from flask import Blueprint, jsonify, request
from services.pedidos_service import cadastro_pedido, listar_pedidos, cancelar_pedido

pedidos_bp = Blueprint('pedidos', __name__, url_prefix='/pedidos')

# Rota para cadastro de pedidos
@pedidos_bp.route('/', methods=['POST'])
def post_pedidos():
    dados = request.get_json()
    resultado, status = cadastro_pedido(dados)
    return jsonify(resultado), status

# Rota para listar pedidos
@pedidos_bp.route('/', methods=['GET'])
def get_pedidos():
    resultado, status = listar_pedidos()
    return jsonify(resultado), status   

# Rota para cancelar um pedido
@pedidos_bp.route('cancelar/<int:id>', methods=['DELETE'])
def delete_pedido(id):
    resultado, status = cancelar_pedido(id)
    return jsonify(resultado), status