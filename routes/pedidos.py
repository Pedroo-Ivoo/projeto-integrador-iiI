from flask import Blueprint, jsonify, request
from services.pedidos_service import cadastro_pedido, listar_pedidos, cancelar_pedido, listar_pedidos_por_cliente, buscar_pedido_por_id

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

# Rota para listar pedidos por cliente
@pedidos_bp.route('/cliente/<int:id_cliente>', methods=['GET'])
def get_pedidos_por_cliente(id_cliente):
    resultado, status = listar_pedidos_por_cliente(id_cliente)
    return jsonify(resultado), status

# Rota para buscar pedido por ID
@pedidos_bp.route('/<int:id_pedido>', methods=['GET'])
def get_pedido_por_id(id_pedido):
    resultado, status = buscar_pedido_por_id(id_pedido)
    return jsonify(resultado), status