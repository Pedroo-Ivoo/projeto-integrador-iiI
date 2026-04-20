from flask import Blueprint, jsonify, request
from services.usuarios_service import cadastra_usuario, listar_usuarios, listar_usuarios_inativos, listar_usuario_por_id, atualizar_usuario, deletar_usuario, reativar_usuario
usuarios_bp = Blueprint('usuarios', __name__, url_prefix='/usuarios')

#Rota para listar todos os usuários ativos
@usuarios_bp.route('/', methods=['GET'])
def get_usuarios():
    resultado, status = listar_usuarios()
    return jsonify(resultado), status

#Rota para listar um usuário específico por ID
@usuarios_bp.route('/<id>', methods=['GET'])
def get_usuario_por_id(id):
    resultado, status = listar_usuario_por_id(id)
    return jsonify(resultado), status

#Rota para listar todos os usuários inativos
@usuarios_bp.route('/inativos', methods=['GET'])
def get_usuarios_inativos():
    resultado, status = listar_usuarios_inativos()
    return jsonify(resultado), status

#Rota para cadastrar um novo usuário
@usuarios_bp.route('/', methods=['POST'])
def post_usuario(): 
    dados = request.get_json()
    resultado, status = cadastra_usuario(dados)
    return jsonify(resultado), status

#Rota para atualizar um usuário existente
@usuarios_bp.route('/<id>', methods=['PUT'])
def put_usuario(id):
    dados = request.get_json()
    resultado, status = atualizar_usuario(id, dados)
    return jsonify(resultado), status

#Rota para deletar um usuário (marcar como inativo)
@usuarios_bp.route('/delete/<id>', methods=['DELETE'])
def delete_usuario(id):
    resultado, status = deletar_usuario(id)
    return jsonify(resultado), status

#Rota para reativar um usuário inativo
@usuarios_bp.route('/reativar/<id>', methods=['PATCH'])
def reativar_usuario_route(id):
    resultado, status = reativar_usuario(id)
    return jsonify(resultado), status