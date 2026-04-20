from config import db

class Pedido(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    data_pedido = db.Column(db.DateTime, nullable=False)
    quantidade_produto = db.Column(db.Integer, nullable=False)
    valor_unitario_produto = db.Column(db.Float, nullable=False)
    desconto_produto = db.Column(db.Float, nullable=True)
    total_produto = db.Column(db.Float, nullable=False)
    total_pedido = db.Column(db.Float, nullable=False)
    status = db.Column(db.String(50), nullable=False)
    ativo = db.Column(db.Boolean, default=True, nullable=False)
    
    id_usuario = db.Column(db.String(150), db.ForeignKey('usuario.id'), nullable=False)
    id_produto = db.Column(db.Integer, db.ForeignKey('produto.id'), nullable=False)
    id_cliente = db.Column(db.Integer, db.ForeignKey('cliente.id'), nullable=False)
    
    #Estabelecendo relacionamento entre as tabelas
    usuario = db.relationship('Usuario', backref='pedidos')
    produto = db.relationship('Produto', backref='pedidos_produto')
    cliente = db.relationship('Cliente', backref='pedidos_cliente')
    
     # Método para converter o objeto em dicionário, facilitando a serialização para JSON
    def to_dict(self):
            return {
                "id": self.id,
                "data_pedido": self.data_pedido,
                "quantidade_produto": self.quantidade_produto,
                "valor_unitario_produto": self.valor_unitario_produto,
                "desconto_produto": self.desconto_produto,
                "total_produto": self.total_produto,
                "total_pedido": self.total_pedido,
                "status": self.status,
                "ativo": self.ativo,
                "id_usuario": self.id_usuario,
                "id_produto": self.id_produto,
                "id_cliente": self.id_cliente
            }