from flask import Blueprint, jsonify, request
from services.clientes_service import cadastro_cliente, listar_cliente, listar_cliente_inativos, listar_cliente_por_id, atualizar_cliente, desativar_cliente, ativar_cliente
clientes_bp = Blueprint('clientes', __name__, url_prefix='/clientes')

#Listar clientes ativos
@clientes_bp.route('/', methods=['GET'])
def get_clientes():
    resultado, status = listar_cliente()
    return jsonify(resultado), status

#Listar clientes inativos
@clientes_bp.route('/inativos', methods=['GET'])
def get_clientes_inativos():
    resultado, status = listar_cliente_inativos()
    return jsonify(resultado), status

#Listar cliente por ID
@clientes_bp.route('/<int:id>', methods=['GET'])
def get_cliente_por_id(id):
    resultado, status = listar_cliente_por_id(id)
    return jsonify(resultado), status

# Cadastrar cliente
@clientes_bp.route('/', methods=['POST'])
def post_clientes():
    dados = request.get_json()
    resultado, status = cadastro_cliente(dados)
    return jsonify(resultado), status

# Atualizar cliente
@clientes_bp.route('/<int:id>', methods=['PUT'])
def put_cliente(id):
    dados = request.get_json()
    resultado, status = atualizar_cliente(id, dados)
    return jsonify(resultado), status

# Desativar cliente
@clientes_bp.route('/delete/<int:id>', methods=['DELETE'])
def delete_desativar_cliente(id):
    resultado, status = desativar_cliente(id)
    return jsonify(resultado), status

# Ativar cliente
@clientes_bp.route('/ativar/<int:id>', methods=['PATCH'])
def patch_ativar_cliente(id):
    resultado, status = ativar_cliente(id)
    return jsonify(resultado), status