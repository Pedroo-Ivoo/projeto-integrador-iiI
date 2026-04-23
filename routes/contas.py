from flask import Blueprint, request, jsonify
from services.contas_service import listar_contas, baixar_conta, buscar_conta_por_id, listar_contas_por_status
contas_bp = Blueprint('contas', __name__, url_prefix='/contas')

# Rotas para exibir todas as contas
@contas_bp.route('/', methods=["GET"])
def get_contas():
    resultado, status = listar_contas()
    return jsonify(resultado), status

# Rota para exibir uma conta específica por ID
@contas_bp.route('/<int:id>', methods=['GET'])
def get_conta_individual(id):
    resultado, status = buscar_conta_por_id(id)
    return jsonify(resultado), status

# Rota para exibir contas por status
@contas_bp.route('/status/<string:status>', methods=['GET'])
def get_contas_por_status(status):  
    resultado, status_code = listar_contas_por_status(status)
    return jsonify(resultado), status_code

#Rota para dar baixa em conta após o pagamento.
@contas_bp.route('/<int:id>', methods=['PUT'])
def put_conta(id):
    resultado, status = baixar_conta(id)
    return jsonify(resultado), status