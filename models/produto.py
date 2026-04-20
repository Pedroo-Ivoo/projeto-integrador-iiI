from config import db


class Produto(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    descricao = db.Column(db.String(255), nullable=False)
    valor_unitario = db.Column(db.Float, nullable=False)
    estoque = db.Column(db.Integer, nullable=False)
    ativo = db.Column(db.Boolean, default=True, nullable=False)

    
    # Método para converter o objeto em dicionário, facilitando a serialização para JSON
    def to_dict(self):
            return {
                "id": self.id,
                "descricao": self.descricao,
                "valor_unitario": self.valor_unitario,
                "estoque": self.estoque
            }
