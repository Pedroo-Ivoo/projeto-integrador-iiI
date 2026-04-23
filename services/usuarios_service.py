from flask import request
from models.usuario import Usuario
from config import db   
#Função para listas usuarios ativos
def listar_usuarios():
    try:
        usuarios = Usuario.query.filter_by(ativo=True).all()
        usuarios_dict = [u.to_dict() for u in usuarios]
        return usuarios_dict, 200
    except Exception as e:
        return {"error": str(e)}, 500

#Função para listas usuarios inativos
def listar_usuarios_inativos():
    try:
        usuarios = Usuario.query.filter_by(ativo=False).all()
        usuarios_dict = [u.to_dict() for u in usuarios]
        return usuarios_dict, 200
    except Exception as e:
        return {"error": str(e)}, 500

#Função para listar um usuário específico por ID, verificando se o usuário existe
def listar_usuario_por_id(id):
    try:
        usuario = Usuario.query.get(id)
        if not usuario:
            return {"error": "Usuário não encontrado"}, 404
        return usuario.to_dict(), 200
    except Exception as e:
        return {"error": str(e)}, 500

#Função para cadastrar um novo usuário, com validação de campos e verificação de duplicidade
def cadastra_usuario(data):
    id = data.get('id',"").strip()
    usuario = data.get('usuario', "").lower().strip()
    nome = data.get('nome', "").title().strip()
    email = data.get('email',"").lower().strip()
    
    if not id:
        return {"error": "O campo 'id' é obrigatório."}, 400
    if not usuario:
        return {"error": "O campo 'usuario' é obrigatório."}, 400
    if not nome:
        return {"error": "O campo 'nome' é obrigatório."}, 400
    if not email:
        return {"error": "O campo 'email' é obrigatório."}, 400
    
    try:
        # Verifica se já existe usuário com mesmo email
        usuario_existente = Usuario.query.filter_by(email=email).first()
        if usuario_existente:
            return {"error": "Usuário com este email já cadastrado."}, 400
        
        novo_usuario = Usuario(id=id, usuario=usuario, nome=nome, email=email)
        db.session.add(novo_usuario)
        db.session.commit()
        
        return {"mensagem": "Usuário registrado com sucesso!"}, 201
    except Exception as e:
        db.session.rollback()
        return {"error": str(e)}, 500
    
def atualizar_usuario(id, data):
    try:
        usuario = Usuario.query.get(id)
        if not usuario:
            return {"error": "Usuário não encontrado"}, 404
        
        
        usuario.usuario = data.get('usuario', usuario.usuario).strip()
        usuario.nome = data.get('nome', usuario.nome).title().strip()
        usuario.email = data.get('email', usuario.email).lower().strip()
        
        db.session.commit()
        
        return {"mensagem": "Usuário atualizado com sucesso!"}, 200
    except Exception as e:
        db.session.rollback()
        return {"error": str(e)}, 500
    
def deletar_usuario(id):
    try:
        usuario = Usuario.query.get(id)
        if not usuario:
            return {"error": "Usuário não encontrado"}, 404
        if usuario.ativo == False:
            return {"error": "Usuário já inativo"}, 400
        usuario.ativo = False
        db.session.commit()
        
        return {"mensagem": "Usuário inativado com sucesso!"}, 200
    except Exception as e:
        db.session.rollback()
        return {"error": str(e)}, 500

def reativar_usuario(id):
    try:
        usuario = Usuario.query.get(id)
        if not usuario:
            return {"error": "Usuário não encontrado"}, 404
        if usuario.ativo == True:
            return {"error": "Usuário já ativo"}, 400
        usuario.ativo = True
        db.session.commit()
        
        return {"mensagem": "Usuário reativado com sucesso!"}, 200
    except Exception as e:
        db.session.rollback()
        return {"error": str(e)}, 500
    