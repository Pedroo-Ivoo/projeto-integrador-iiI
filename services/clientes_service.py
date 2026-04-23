from models.cliente import Cliente
from config import db

#Listar clientes ativos
def listar_cliente():
    try:
        clientes = Cliente.query.filter_by(ativo=True).all()
        produtos_dict = [p.to_dict() for p in clientes]

        return produtos_dict, 200
    except Exception as e:
        return {"error": str(e)}, 500

#Listar clientes inativos
def listar_cliente_inativos():
    try:
        clientes = Cliente.query.filter_by(ativo=False).all()
        produtos_dict = [p.to_dict() for p in clientes]

        return produtos_dict, 200
    except Exception as e:
        return {"error": str(e)}, 500

#Listar cliente por ID    
def listar_cliente_por_id(id):
    try:
        cliente = Cliente.query.get(id)
        if not cliente:
            return {"error": "Cliente não encontrado"}, 404
        return cliente.to_dict(), 200
    except Exception as e:
        return {"error": str(e)}, 500
    
# Função para cadastrar um novo cliente, com validação de campos e verificação de duplicidade
def cadastro_cliente(data):
    nome = data.get('nome', "").title().strip()
    documento = data.get('documento', "").strip().replace('.', '').replace('-', '')
    endereco = data.get('endereco', "").title().strip()
    telefone = data.get('telefone', "").strip().replace('.', '').replace('-', '')

    # Validação dos campos
    if not nome:
        return {"error": "O nome do cliente é obrigatório."}, 400
    if not documento:
        return {"error": "O documento é obrigatório."}, 400
    if not endereco:
        return {"error": "O endereço é obrigatório."}, 400
    if not telefone:
        return {"error": "O telefone é obrigatório."}, 400
    try:
        # Verifica se o cliente já existe
        cliente_existente = Cliente.query.filter_by(documento=documento).first()
        if cliente_existente:
            return {"error": "Cliente já cadastrado."}, 400
        
        # Aqui você salvaria no banco
        novo_cliente = Cliente(nome=nome, documento=documento,  endereco=endereco, telefone=telefone) 
        db.session.add(novo_cliente)
        db.session.commit()
        return {"mensagem": "Cadastro realizado!"}, 201
    except Exception as e:
        return {"error": str(e)}, 500

# Função para atualizar um cliente existente, com validação de campos e verificação de existência
def atualizar_cliente(id, data):
    try:
        cliente = Cliente.query.get(id)
        if not cliente:
            return {"error": "Cliente não encontrado"}, 404
        
        cliente.nome = data.get('nome', cliente.nome).title().strip()
        cliente.documento = data.get('documento', cliente.documento).strip()
        cliente.endereco = data.get('endereco', cliente.endereco).title().strip()
        cliente.telefone = data.get('telefone', cliente.telefone).strip()
        
        db.session.commit()
        return {"mensagem": "Cliente atualizado!"}, 200
    except Exception as e:
        return {"error": str(e)}, 500

# Função para desativar um cliente, marcando-o como inativo no banco de dados    
def desativar_cliente(id):
    try:
        cliente = Cliente.query.get(id)
        if not cliente:
            return {"error": "Cliente não encontrado"}, 404
        if not cliente.ativo:
            return {"error": "Cliente já está desativado."}, 400
        
        cliente.ativo = False
        db.session.commit()
        return {"mensagem": "Cliente desativado!"}, 200
    except Exception as e:
        return {"error": str(e)}, 500

# Função para ativar um cliente, marcando-o como ativo no banco de dados    
def ativar_cliente(id):
    try:
        cliente = Cliente.query.get(id)
        if not cliente:
            return {"error": "Cliente não encontrado"}, 404
        if cliente.ativo:
            return {"error": "Cliente já está ativo."}, 400
        
        cliente.ativo = True
        db.session.commit()
        return {"mensagem": "Cliente ativado!"}, 200
    except Exception as e:
        return {"error": str(e)}, 500