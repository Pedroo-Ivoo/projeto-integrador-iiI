from config import db
from datetime import datetime

class ContasReceber(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    data_vencimento = db.Column(db.DateTime, nullable=False)
    data_pagamento = db.Column(db.DateTime, nullable=True)
    status = db.Column(db.String(50), nullable=False)
    juros = db.Column(db.Float, nullable=False)
    dias_em_atraso = db.Column(db.Integer, nullable=False)
    valor_total_conta = db.Column(db.Float, nullable=False)
    
    id_usuario = db.Column(db.String(150), db.ForeignKey('usuario.id'), nullable=False)
    id_pedido = db.Column(db.Integer, db.ForeignKey('pedido.id'), nullable=False)
    id_cliente = db.Column(db.Integer, db.ForeignKey('cliente.id'), nullable=False)
    
    #Estabelecendo relacionamento entre as tabelas
    usuario = db.relationship('Usuario', backref='contas_usuario')
    pedido = db.relationship('Pedido', backref='financeiro_pedido')
    cliente = db.relationship('Cliente', backref='contas_cliente')
    
     # Método para converter o objeto em dicionário, facilitando a serialização para JSON
    def to_dict(self):
        hoje = datetime.now().date()
        vencimento = self.data_vencimento.date()
        dias_em_atraso = 0
        juros_calculado = 0
        
        # Só calcula se estiver aberto e a data de hoje for maior que o vencimento
        if self.status == 'Pendente' and hoje > vencimento:
            dias_em_atraso = (hoje - vencimento).days
            # Exemplo: 0.1% de juros por dia sobre o valor da conta
            taxa_diaria = 0.001 
            juros_calculado = self.valor_total_conta * taxa_diaria * dias_em_atraso
        return {
            "id": self.id,
            "data_vencimento": self.data_vencimento.strftime('%d/%m/%Y'),
            "data_pagamento": self.data_pagamento.strftime('%d/%m/%Y %H:%M') if self.data_pagamento else None,
            "status": self.status,
            "juros": round(juros_calculado,2),
            "dias_em_atraso": dias_em_atraso,
            "valor_total_conta": self.valor_total_conta,
            "valor_com_juros": round(self.valor_total_conta + juros_calculado, 2),
            "id_usuario": self.id_usuario,
            "id_pedido": self.id_pedido,
            "id_cliente": self.id_cliente
        }