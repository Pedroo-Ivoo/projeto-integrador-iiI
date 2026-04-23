from datetime import datetime, timedelta

from models.pedidos import Pedido
from models.produto import Produto
from models.historico_produto import HistoricoProduto
from models.contas_receber import ContasReceber
from config import db

# Função para listar todos os pedidos
def listar_pedidos():
    try:
        pedidos = Pedido.query.all()
        pedidos_dict = [p.to_dict() for p in pedidos]
        return pedidos_dict, 200
    except Exception as e:
        return {"error": str(e)}, 500

#Função para bucar pedidos por ID
def buscar_pedido_por_id(id_pedido):
    try:
        pedido = Pedido.query.get(id_pedido)
        if pedido:
            return pedido.to_dict(), 200
        else:
            return {"error": "Pedido não encontrado."}, 404
    except Exception as e:
        return {"error": str(e)}, 500

# Função para listar pedidos por cliente    
def listar_pedidos_por_cliente(id_cliente):
    try:
        pedidos = Pedido.query.filter_by(id_cliente=id_cliente).all()
        pedidos_dict = [p.to_dict() for p in pedidos]
        return pedidos_dict, 200
    except Exception as e:
        return {"error": str(e)}, 500    


# Função para cadastrar um pedido
def cadastro_pedido(data):
    
    
    data_pedido = datetime.now()
    quantidade_produto = int(data.get('quantidade_produto', ""))
    desconto_produto = float(data.get('desconto_produto', 0))
    
    
    id_usuario = data.get('id_usuario', "").strip()
    id_produto = data.get('id_produto',"")
    id_cliente = data.get('id_cliente',"")
    status = data.get('status', 'pendente').lower().strip()  # Padrão para 'Pendente' se não for fornecido
    
    if not data_pedido:
        return {"error": "A data do pedido é obrigatória."}, 400
    if not quantidade_produto:
        return {"error": "A quantidade do produto é obrigatória."}, 400
    if quantidade_produto <=0:
        return {"error": "Quantidade do produto não pode ser negativa."}, 400
    if desconto_produto < 0:
        return {"error": "O valor do desconto não pode ser negativo."}, 400
    try:
        #Consulta para verificar se o produto existe e obter o estoque atual
        produto = Produto.query.get(id_produto)
        if not produto:
            return {"error": "Produto não encontrado."}, 404
        valor_unitario_produto = float(data.get('valor_unitario_produto', produto.valor_unitario))
        
        if not valor_unitario_produto:
            return {"error": "O valor unitário do produto é obrigatório."}, 400
        
        if produto.estoque < quantidade_produto:
            return {"error": "Estoque insuficiente para o pedido."}, 400
        
        # Calcular o total do produto considerando o desconto
        total_produto = (quantidade_produto * valor_unitario_produto)
        if desconto_produto > total_produto:
            return {
                "error": f"Desconto inválido. O valor máximo permitido é R$ {total_produto:.2f}"
            }, 400
        
        total = (quantidade_produto * valor_unitario_produto) - desconto_produto
        
        # Atualizar o estoque do produto
        produto.estoque -= quantidade_produto
        
        # Criar o pedido
        novo_pedido = Pedido(
            data_pedido=datetime.now(),
            quantidade_produto=quantidade_produto,
            valor_unitario_produto=valor_unitario_produto,
            desconto_produto=desconto_produto,
            total_produto=total_produto,
            total_pedido=total,  # Considerando que o total do pedido pode conter desconto
            id_usuario=id_usuario,
            id_produto=id_produto,
            id_cliente=id_cliente,
            status=status
        )
        db.session.add(novo_pedido)
        db.session.flush()
        
        # Se o pedido for pendente, criar uma conta a receber
        if status == 'pendente':
        # Definindo uma data de vencimento (ex: 30 dias a partir de hoje)
            vencimento = datetime.now() + timedelta(days=30)
            
            nova_conta = ContasReceber(
                data_vencimento=vencimento,
                data_pagamento=None, 
                status=status,
                juros=0.0,
                dias_em_atraso=0,
                valor_total_conta = total,  
                id_usuario=id_usuario,
                id_pedido=novo_pedido.id, 
                id_cliente=id_cliente
            )
            db.session.add(nova_conta)
        # Se o pedido for pago, criar uma conta a receber já com status pago
        if status == 'pago':
            nova_conta = ContasReceber(
                data_vencimento=datetime.now(),
                data_pagamento=datetime.now(), 
                status=status,
                juros=0.0,
                dias_em_atraso=0,
                valor_total_conta = total,
                id_usuario=id_usuario,
                id_pedido=novo_pedido.id, 
                id_cliente=id_cliente
            )
            db.session.add(nova_conta)
        # Registrar o histórico do produto
        novo_historico = HistoricoProduto(
            data_movimento=datetime.now(),
            historico=f"Venda - Pedido #{novo_pedido.id}",
            quantidade=quantidade_produto,
            saldo=produto.estoque,
            id_usuario=id_usuario,
            id_produto=id_produto,
            id_pedido=novo_pedido.id
        )
        
        db.session.add(novo_historico)
        db.session.commit()
        return {"message": "Pedido cadastrado com sucesso e estoque atualizado com sucesso."}, 201
    except Exception as e:      
        db.session.rollback()
        return {"error": str(e)}, 500   

# Função para cancelar um pedido    
def cancelar_pedido(id_pedido):
    try:
        # Consulta para verificar se o pedido existe e seu status atual
        pedido = Pedido.query.get(id_pedido)
        
        if not pedido:
            return {"error": "Pedido não encontrado."}, 404
        
        if pedido.status == 'cancelado':
            return {"error": "Pedido já está cancelado."}, 400
        
        # Consulta para obter o produto relacionado ao pedido e atualizar o estoque
        produto = Produto.query.get(pedido.id_produto)
        if produto:
            produto.estoque += pedido.quantidade_produto
        
        # Consulta para atualizar o status da conta a receber relacionada ao pedido    
        conta = ContasReceber.query.filter_by(id_pedido=id_pedido).first()
        if conta:
            conta.status = 'cancelado'
        
        # Registrar o histórico do produto para o estorno    
        novo_historico = HistoricoProduto(
            data_movimento=datetime.now(),
            historico=f"Estorno - Pedido #{pedido.id} Cancelado",
            quantidade=pedido.quantidade_produto,
            saldo=produto.estoque,
            id_usuario=pedido.id_usuario,
            id_produto=pedido.id_produto,
            id_pedido=pedido.id)
        # Atualizar o status do pedido para 'Cancelado'
        pedido.status = 'cancelado'
        # Salvar as alterações no banco de dados
        db.session.add(novo_historico)
        db.session.commit()
        return {"message": "Pedido cancelado e estoque atualizado com sucesso."}, 200
    except Exception as e:
        db.session.rollback()
        return {"error": str(e)}, 500