from models.contas_receber import ContasReceber
from config import db
from datetime import datetime

# Função para listar todas as contas a receber
def listar_contas():
    try:
        contas = ContasReceber.query.all()
        contas_dict = [c.to_dict() for c in contas]
        return contas_dict, 200
    except Exception as e:
        return {"error": str(e)}, 500

# Função para buscar uma conta por ID
def buscar_conta_por_id(id):
    try:
        conta = ContasReceber.query.get(id)
        if not conta:
            return {"error": "Conta não encontrada"}, 404
        
        return conta.to_dict(), 200
    except Exception as e:
        return {"error": str(e)}, 500

# Função para listar contas por status (Pendente, Pago, Cancelado)   
def listar_contas_por_status(status):
    try:
        status_busca = status.strip().lower()
        contas = ContasReceber.query.filter_by(status=status_busca).all()
        contas_dict = [c.to_dict() for c in contas]
        return contas_dict, 200
    except Exception as e:
        return {"error": str(e)}, 500

# Função para baixar uma conta (marcar como paga)
def baixar_conta(id_conta):
    try:
        conta = ContasReceber.query.get(id_conta)
        # Verifica se a conta existe
        if not conta:
            return {"error": "Conta não encontrada"}, 404
        # Verifica se a conta já está paga
        if conta.status == 'Pago':
            return {"message": "Conta já está paga"}, 400
        # Declara as do dia de hoje e a data de vencimento da conta
        hoje = datetime.now()
        vencimento = conta.data_vencimento
        # Calcula os dias em atraso e os juros, se houver
        if hoje> vencimento:
            atraso = (hoje - vencimento).days
            taxa = 0.001
            conta.juros = conta.valor_total_conta * taxa * atraso
            conta.dias_em_atraso = atraso
        else:
            # Se não houver atraso, zera os juros e os dias em atraso
            conta.juros = 0
            conta.dias_em_atraso = 0
        # Atualiza o status da conta para "Pago" e registra a data de pagamento    
        conta.status = 'pago'
        conta.data_pagamento = hoje
        
        #Salva as alterações no banco de dados
        db.session.commit()
        
        return {
            "message": "Pagamento baixado com sucesso!",
            "valor_pago": round(conta.valor_total_conta + conta.juros, 2)
        }, 200

    except Exception as e:
        db.session.rollback()
        return {"error": str(e)}, 500