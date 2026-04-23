from models.produto import Produto
from models.historico_produto import HistoricoProduto
from datetime import datetime
from config import db
# Função para listar os produtos ativos
def listar_produtos():
    try:
        produtos = Produto.query.filter_by(ativo=True).all()
        produtos_dict = [p.to_dict() for p in produtos]

        return produtos_dict, 200
    except Exception as e:
        return {"error": str(e)}, 500
    
#FFunção para listas os produtos inativos
def listar_produtos_inativos():
    try:
        produtos = Produto.query.filter_by(ativo=False).all()
        produtos_dict = [p.to_dict() for p in produtos]

        return produtos_dict, 200
    except Exception as e:
        return {"error": str(e)}, 500
# Função para listar um produto específico por ID, verificando se o produto existe    
def listar_produto_por_id(id):
    try:
        produto = Produto.query.get(id)
        if not produto:
            return {"error": "Produto não encontrado"}, 404
        return produto.to_dict(), 200
    except Exception as e:
        return {"error": str(e)}, 500
    
# Função para cadastrar um novo produto, com validação de campos e verificação de duplicidade
def cadastro_produto(data):
    descricao = data.get('descricao', "").title().strip()
    valor_unitario = data.get('valor_unitario', "")
    estoque = data.get('estoque', "")
    id_usuario = data.get('id_usuario', "").strip()
    
    # Validação dos campos
    if not descricao:
        return {"error": "A descrição do produto é obrigatória."}, 400
    if not valor_unitario:
        return {"error": "O valor unitário do produto é obrigatório."}, 400
    if not estoque:
        return {"error": "A quantidade em estoque do produto é obrigatória."}, 400
    if valor_unitario < 0:
        return {"error": "O valor unitário deve ser um número positivo."}, 400
    try:
        # Verifica se já existe produto com mesma descrição
        produto_existente = Produto.query.filter_by(descricao=descricao).first()
        if produto_existente:
            return {"error": "Produto já cadastrado."}, 400
        
        # Aqui você salvaria no banco
        novo_produto = Produto(descricao=descricao, valor_unitario=valor_unitario, estoque=estoque)
        db.session.add(novo_produto)
        db.session.flush()  # Garante que o ID do produto seja gerado antes de criar o histórico
        
        novo_historico = HistoricoProduto(
            data_movimento=datetime.now(),
            historico="Saldo Inicial - Cadastro de Produto",
            quantidade=novo_produto.estoque,
            saldo=novo_produto.estoque,
            id_usuario=id_usuario, 
            id_produto=novo_produto.id
        )
        db.session.add(novo_historico)
        db.session.commit()
        
        return {"mensagem": "Cadastro realizado!"}, 201
    except Exception as e:
        return {"error": str(e)}, 500

# Função para atualizar o estoque do produto, registrando o histórico do movimento
def atualizar_estoque(id, data):
    try:
        #Dados necessários para o ajuste de estoque
        id_produto = id
        nova_quantidade = int(data.get('nova_quantidade', 0))
        #Dados para o histórico
        data_movimento=datetime.now()
        historico = data.get('historico', "Ajuste Manual")
        id_usuario= data.get('id_usuario', "").strip()
        id_pedido=None
    
        produto = Produto.query.get(id_produto)
        if not produto:
            return {"error": "Produto não encontrado"}, 404
        if nova_quantidade < 0:
            return {"error": "A nova quantidade deve ser um número inteiro positivo."}, 400
        estoque_antigo = produto.estoque
        produto.estoque = nova_quantidade + estoque_antigo
        
        #Atualiza o estoque do produto
        db.session.add(produto)
        db.session.flush()
        #Registra o histórico do movimento
        novo_historico = HistoricoProduto(
            data_movimento=data_movimento,
            historico=historico,
            quantidade=nova_quantidade,
            saldo=produto.estoque,
            id_usuario=id_usuario,
            id_produto=id_produto,
            id_pedido=id_pedido)
        db.session.add(novo_historico)
        db.session.commit()
        return {"message": "Estoque atualizado com sucesso",
            "saldo_anterior": estoque_antigo,
            "saldo_atual": produto.estoque}, 200
    except ValueError:
        return {"error": "A quantidade informada deve ser um número inteiro."}, 400
    except Exception as e:
        db.session.rollback()
        return {"error": str(e)}, 500

def atualizar_valor_e_nome(id, data):
    try:
        id_produto = id
        produto = Produto.query.get(id_produto)
        if not produto:
            return {"error": "Produto não encontrado"}, 404
    
        novo_valor = float(data.get('novo_valor', produto.valor_unitario))
        if novo_valor < 0:
            return {"error": "O novo valor deve ser um número positivo."}, 400
        
            
        produto.descricao =  data.get('novo_nome', produto.descricao).title().strip()
        produto.valor_unitario = novo_valor
        db.session.add(produto)
        db.session.commit()
        
        return {"message": "Produto atualizado com sucesso",
            "novo_valor": produto.valor_unitario,
            "novo_nome": produto.descricao}, 200
    except ValueError:
        return {"error": "O valor informado deve ser um número."}, 400
    except Exception as e:
        db.session.rollback()
        return {"error": str(e)}, 500


def deletar_produto(id):
    try:
        produto = Produto.query.get(id)
        
        if not produto:
            return {"error": "Produto não encontrado"}, 404
        if produto.ativo == False:
            return {"message": "Produto já está inativo"}, 400
        # Em vez de deletar, marcamos como inativo
        produto.ativo = False
        db.session.add(produto)
        db.session.commit()
        
        return {"message": "Produto marcado como inativo com sucesso."}, 200
    except Exception as e:
        db.session.rollback()
        return {"error": str(e)}, 500

# Função para reativar um produto inativo, verificando se o produto existe e seu status atual   
def reativar_produto(id):
    try:
        produto = Produto.query.get(id)
        
        if not produto:
            return {"error": "Produto não encontrado"}, 404
        if produto.ativo == True:
            return {"message": "Produto já está ativo"}, 400
        # Reativa o produto
        produto.ativo = True
        db.session.add(produto)
        db.session.commit()
        
        return {"message": "Produto reativado com sucesso."}, 200
    except Exception as e:
        db.session.rollback()
        return {"error": str(e)}, 500