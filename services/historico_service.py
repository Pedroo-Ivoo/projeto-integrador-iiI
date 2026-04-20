from models.historico_produto import HistoricoProduto
from config import db

def lista_historico():
    try:
        historico = HistoricoProduto.query.all()
        historico_dict = [h.to_dict() for h in historico]
        return historico_dict, 200
    except Exception as e:
        return {"error": str(e)}, 500