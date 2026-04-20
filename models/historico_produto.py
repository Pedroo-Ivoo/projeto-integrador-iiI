from config import db 


class HistoricoProduto(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    data_movimento = db.Column(db.DateTime, nullable=False)
    historico = db.Column(db.String(255), nullable=False)
    quantidade = db.Column(db.Integer, nullable=False)
    saldo = db.Column(db.Integer, nullable=False)
    
    id_usuario = db.Column(db.String(150), db.ForeignKey('usuario.id'), nullable=False)
    id_produto = db.Column(db.Integer, db.ForeignKey('produto.id'), nullable=False)
    id_pedido = db.Column(db.Integer, db.ForeignKey('pedido.id'), nullable=True)    
    
    #Estabelecendo relacionamento entre as tabelas
    usuario = db.relationship('Usuario', backref='historicos_usuario')
    produto = db.relationship('Produto', backref='historicos_estoque')
    pedido = db.relationship('Pedido', backref='movimentacoes_pedido')
    
     # Método para converter o objeto em dicionário, facilitando a serialização para JSON
    def to_dict(self):
            return {
                "id": self.id,
                "data_movimento": self.data_movimento,
                "historico": self.historico,
                "quantidade": self.quantidade,
                "saldo": self.saldo,
                "id_usuario": self.id_usuario,
                "id_produto": self.id_produto,
                "id_pedido": self.id_pedido
            }