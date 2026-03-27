
from tabela_livros_oficial_2026 import TABELA_LIVROS_OFICIAL_2026

class LivrosCalculator2026:
    """
    Calculadora especializada para Livros usando tabela oficial 2026
    """
    
    def __init__(self, tipo_anuncio="Classico", reputacao="verde"):
        """
        Args:
            tipo_anuncio: "Classico" ou "Premium"
            reputacao: "verde" ou "amarela"
        """
        self.tipo_anuncio = tipo_anuncio
        self.reputacao = reputacao.lower()
        
        # Comissões por tipo de anúncio (em decimal: 0.14 = 14%)
        self.comissoes = {
            "Classico": 0.14,
            "Premium": 0.19
        }
        self.comissao_taxa = self.comissoes.get(tipo_anuncio, 0.14)
    
    def calcular_custo_operacional(self, preco, peso_kg):
        """
        Calcula o custo operacional para Livros usando tabela oficial
        
        Args:
            preco: Preço do livro em R$
            peso_kg: Peso do livro em kg
            
        Returns:
            dict com custo, faixa_peso, faixa_preco
        """
        # Encontrar índice da faixa de peso
        idx_peso = 0
        faixa_peso = None
        for i, fp in enumerate(TABELA_LIVROS_OFICIAL_2026["faixas_peso"]):
            if fp["min"] <= peso_kg <= fp["max"]:
                idx_peso = i
                faixa_peso = fp
                break
        
        if faixa_peso is None:
            idx_peso = len(TABELA_LIVROS_OFICIAL_2026["faixas_peso"]) - 1
            faixa_peso = TABELA_LIVROS_OFICIAL_2026["faixas_peso"][-1]
        
        # Encontrar índice da faixa de preço
        idx_preco = 0
        faixa_preco = None
        for i, fp in enumerate(TABELA_LIVROS_OFICIAL_2026["faixas_preco"]):
            if fp["min"] <= preco <= fp["max"]:
                idx_preco = i
                faixa_preco = fp
                break
        
        if faixa_preco is None:
            idx_preco = len(TABELA_LIVROS_OFICIAL_2026["faixas_preco"]) - 1
            faixa_preco = TABELA_LIVROS_OFICIAL_2026["faixas_preco"][-1]
        
        # Obter custo da tabela correta (verde ou amarela)
        if self.reputacao == "amarela":
            tabela = TABELA_LIVROS_OFICIAL_2026["custos_amarela"]
        else:
            tabela = TABELA_LIVROS_OFICIAL_2026["custos_verde"]
        
        custo = tabela[idx_peso][idx_preco]
        
        return {
            "custo": custo,
            "faixa_peso": faixa_peso["label"],
            "faixa_preco": faixa_preco["label"]
        }
    
    def verificar_frete_gratis(self, preco):
        """
        Verifica qual tipo de frete grátis se aplica
        
        Args:
            preco: Preço do livro em R$
            
        Returns:
            dict com informações do frete
        """
        if preco < 19:
            return {
                "frete_gratis": False,
                "descricao": "Sem frete grátis"
            }
        elif preco < 79:
            return {
                "frete_gratis": True,
                "tipo": "PADRÃO",
                "descricao": "Frete grátis PADRÃO"
            }
        else:
            return {
                "frete_gratis": True,
                "tipo": "RÁPIDO",
                "descricao": "Frete grátis RÁPIDO (obrigatório)"
            }
