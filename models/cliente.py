from config import db
from sqlalchemy import CHAR


class Cliente(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(150), nullable=False)
    documento = db.Column(db.String(50), nullable=False, unique=True)
    endereco = db.Column(db.String(150), nullable=False)
    telefone = db.Column(db.String(20), nullable=False)
    ativo = db.Column(db.Boolean, default=True, nullable=False)
    
    # Método para converter o objeto em dicionário, facilitando a serialização para JSON
    def to_dict(self):
            return {
                "id": self.id,
                "nome": self.nome,
                "documento": self.documento,
                "endereco": self.endereco,
                "telefone": self.telefone,
                "ativo": self.ativo
            }
