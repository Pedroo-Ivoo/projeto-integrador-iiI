from flask import Blueprint, request, jsonify
from services.contas_service import listar_contas, baixar_conta, buscar_conta_por_id
contas_bp = Blueprint('contas', __name__, url_prefix='/contas')

@contas_bp.route('/', methods=["GET"])
def get_contas():
    resultado, status = listar_contas()
    return jsonify(resultado), status

@contas_bp.route('/<int:id>', methods=['GET'])
def get_conta_individual(id):
    resultado, status = buscar_conta_por_id(id)
    return jsonify(resultado), status

@contas_bp.route('/<int:id>', methods=['PUT'])
def put_conta(id):
    resultado, status = baixar_conta(id)
    return jsonify(resultado), status