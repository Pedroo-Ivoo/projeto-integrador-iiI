from flask import Blueprint, jsonify, request
from services.produtos_service import cadastro_produto, listar_produtos, atualizar_estoque, deletar_produto, reativar_produto, listar_produtos_inativos, listar_produto_por_id, atualizar_valor_e_nome

produtos_bp = Blueprint('produtos', __name__, url_prefix='/produtos')
# Rotas para produtos, utilizando as funções do serviço de produtos para cada operação correspondente
#Rota para cadastro dos produtos
@produtos_bp.route('/', methods=['POST'])
def post_produto():
    dados = request.get_json()
    resultado, status = cadastro_produto(dados)
    return jsonify(resultado), status

#Rota para listar os produtos ativos
@produtos_bp.route('/', methods=['GET'])
def get_produtos():
    resultado, status = listar_produtos()
    return jsonify(resultado), status

#Rota para listar os produtos inativos
@produtos_bp.route('/inativos', methods=['GET'])
def get_produtos_inativos():
    resultado, status = listar_produtos_inativos()
    return jsonify(resultado), status

#Rota para listar um produto específico por ID
@produtos_bp.route('/<int:id>', methods=['GET'])
def get_produto_por_id(id):
    resultado, status = listar_produto_por_id(id)
    return jsonify(resultado), status

#Rota para atualizar o valor e nome do produto
@produtos_bp.route('/atualizar/<int:id>', methods=['PUT'])
def put_atualizar_produto(id):
    dados = request.get_json()
    resultado, status = atualizar_valor_e_nome(id, dados)
    return jsonify(resultado), status

# Rota para atualizar o estoque
@produtos_bp.route('estoque/<int:id>', methods=['PUT'])
def put_produto(id):
    dados = request.get_json()
    resultado, status = atualizar_estoque(id, dados)
    return jsonify(resultado), status 

# Rota para deletar um produto (inativar)
@produtos_bp.route('/delete/<int:id>', methods=['DELETE'])
def delete_produto(id):
    resultado, status = deletar_produto(id)
    return jsonify(resultado), status

# Rota para reativar um produto
@produtos_bp.route('/reativar/<int:id>', methods=['PATCH'])
def patch_produto(id):
    resultado, status = reativar_produto(id)
    return jsonify(resultado), status