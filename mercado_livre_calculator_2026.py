"""
Calculadora de Custos do Mercado Livre - Março 2026
Implementa as novas regras de precificação com Custo Operacional + Peso
"""

from config_ml_2026 import (
    MERCADO_LIVRE_CUSTO_OPERACIONAL_2026,
    MERCADO_LIVRE_FRETE_GRATIS_RAPIDO_2026,
    encontrar_faixa_peso,
    calcular_custo_operacional_ml,
    calcular_frete_gratis_rapido_ml,
    MERCADO_LIVRE_FRETE_GRATIS_PADRAO_MIN,
    MERCADO_LIVRE_FRETE_GRATIS_PADRAO_MAX,
    MERCADO_LIVRE_FRETE_GRATIS_RAPIDO_MIN,
)


class MercadoLivreCalculator2026:
    """
    Calculadora de custos do Mercado Livre com as novas regras de Março 2026
    """
    
    # Comissões por tipo de anúncio
    COMISSAO_CLASSICO = 0.14  # 14%
    COMISSAO_PREMIUM = 0.19   # 19%
    
    def __init__(self, tipo_anuncio="Clássico"):
        """
        Inicializa a calculadora
        
        Args:
            tipo_anuncio: "Clássico" ou "Premium"
        """
        self.tipo_anuncio = tipo_anuncio
        self.comissao_taxa = (
            self.COMISSAO_CLASSICO 
            if tipo_anuncio.lower() == "clássico" 
            else self.COMISSAO_PREMIUM
        )
    
    def calcular_comissao(self, preco):
        """
        Calcula a comissão do Mercado Livre
        
        Args:
            preco: Preço do produto em R$
            
        Returns:
            Float com o valor da comissão em R$
        """
        return preco * self.comissao_taxa
    
    def calcular_custo_operacional(self, preco, peso_kg):
        """
        Calcula o custo operacional baseado no preço e peso
        Aplica-se a TODOS os produtos
        
        Args:
            preco: Preço do produto em R$
            peso_kg: Peso do produto em kg
            
        Returns:
            Dict com informações do custo operacional:
            {
                "custo": float,
                "faixa_peso": str,
                "faixa_preco": str
            }
        """
        custo = calcular_custo_operacional_ml(preco, peso_kg)
        faixa_peso = encontrar_faixa_peso(peso_kg)
        
        # Determinar faixa de preço
        if preco <= 18.99:
            faixa_preco = "R$ 0 a R$ 18,99"
        elif preco <= 48.99:
            faixa_preco = "R$ 19 a R$ 48,99"
        elif preco <= 78.99:
            faixa_preco = "R$ 49 a R$ 78,99"
        elif preco <= 99.99:
            faixa_preco = "R$ 79 a R$ 99,99"
        elif preco <= 119.99:
            faixa_preco = "R$ 100 a R$ 119,99"
        elif preco <= 149.99:
            faixa_preco = "R$ 120 a R$ 149,99"
        elif preco <= 199.99:
            faixa_preco = "R$ 150 a R$ 199,99"
        else:
            faixa_preco = "A partir de R$ 200"
        
        return {
            "custo": custo,
            "faixa_peso": faixa_peso,
            "faixa_preco": faixa_preco
        }
    
    def verificar_frete_gratis(self, preco):
        """
        Verifica o tipo de frete grátis aplicável ao produto
        
        Args:
            preco: Preço do produto em R$
            
        Returns:
            Dict com informações sobre frete grátis:
            {
                "tipo": str ("nenhum", "padrao", "rapido_obrigatorio"),
                "descricao": str
            }
        """
        if preco < MERCADO_LIVRE_FRETE_GRATIS_PADRAO_MIN:
            return {
                "tipo": "nenhum",
                "descricao": "Sem frete grátis (produto abaixo de R$ 19)"
            }
        elif preco <= MERCADO_LIVRE_FRETE_GRATIS_PADRAO_MAX:
            return {
                "tipo": "padrao",
                "descricao": "Frete grátis PADRÃO (oferecido pelo ML)"
            }
        else:  # preco >= MERCADO_LIVRE_FRETE_GRATIS_RAPIDO_MIN
            return {
                "tipo": "rapido_obrigatorio",
                "descricao": "Frete grátis RÁPIDO (obrigatório)"
            }
    
    def calcular_custo_frete_gratis_rapido_opcional(self, peso_kg):
        """
        Calcula o custo OPCIONAL por oferecer frete grátis rápido
        (apenas para produtos abaixo de R$ 79)
        
        Args:
            peso_kg: Peso do produto em kg
            
        Returns:
            Dict com informações do custo:
            {
                "custo": float,
                "faixa_peso": str
            }
        """
        custo = calcular_frete_gratis_rapido_ml(peso_kg)
        faixa_peso = encontrar_faixa_peso(peso_kg)
        
        return {
            "custo": custo,
            "faixa_peso": faixa_peso
        }
    
    def calcular_custos_totais(self, preco, peso_kg, oferecer_frete_rapido=False):
        """
        Calcula todos os custos do Mercado Livre para um produto
        
        Args:
            preco: Preço do produto em R$
            peso_kg: Peso do produto em kg
            oferecer_frete_rapido: Se True, calcula custo de frete rápido opcional
                                   (apenas para produtos < R$ 79)
            
        Returns:
            Dict com breakdown completo de custos:
            {
                "preco": float,
                "peso_kg": float,
                "tipo_anuncio": str,
                "comissao_taxa": float,
                "comissao_valor": float,
                "custo_operacional": dict,
                "frete_gratis": dict,
                "custo_frete_rapido_opcional": dict ou None,
                "custo_total": float,
                "custo_total_com_frete_rapido": float,
                "resumo": str
            }
        """
        # Calcular comissão
        comissao_valor = self.calcular_comissao(preco)
        
        # Calcular custo operacional (sempre aplicado)
        custo_op = self.calcular_custo_operacional(preco, peso_kg)
        
        # Verificar frete grátis
        frete_info = self.verificar_frete_gratis(preco)
        
        # Calcular custo de frete rápido opcional (se aplicável)
        custo_frete_rapido_opcional = None
        if preco < MERCADO_LIVRE_FRETE_GRATIS_RAPIDO_MIN and oferecer_frete_rapido:
            custo_frete_rapido_opcional = self.calcular_custo_frete_gratis_rapido_opcional(peso_kg)
        
        # Custo total padrão (comissão + custo operacional)
        custo_total = comissao_valor + custo_op["custo"]
        
        # Custo total com frete rápido opcional (se aplicável)
        custo_total_com_frete_rapido = custo_total
        if custo_frete_rapido_opcional:
            custo_total_com_frete_rapido = comissao_valor + custo_frete_rapido_opcional["custo"]
        
        # Gerar resumo
        resumo = self._gerar_resumo(
            preco, peso_kg, comissao_valor, custo_op, 
            frete_info, custo_frete_rapido_opcional, 
            custo_total, custo_total_com_frete_rapido
        )
        
        return {
            "preco": preco,
            "peso_kg": peso_kg,
            "tipo_anuncio": self.tipo_anuncio,
            "comissao_taxa": self.comissao_taxa,
            "comissao_valor": comissao_valor,
            "custo_operacional": custo_op,
            "frete_gratis": frete_info,
            "custo_frete_rapido_opcional": custo_frete_rapido_opcional,
            "custo_total": custo_total,
            "custo_total_com_frete_rapido": custo_total_com_frete_rapido,
            "resumo": resumo
        }
    
    def _gerar_resumo(self, preco, peso_kg, comissao, custo_op, frete_info, 
                      custo_frete_rapido, custo_total, custo_total_frete_rapido):
        """
        Gera um resumo textual dos custos
        """
        linhas = []
        linhas.append(f"Produto: R$ {preco:.2f} | Peso: {peso_kg:.2f} kg")
        linhas.append(f"Tipo de Anúncio: {self.tipo_anuncio}")
        linhas.append(f"Comissão ({self.comissao_taxa*100:.0f}%): R$ {comissao:.2f}")
        linhas.append(f"Custo Operacional: R$ {custo_op['custo']:.2f}")
        linhas.append(f"  └─ Faixa Peso: {custo_op['faixa_peso']}")
        linhas.append(f"  └─ Faixa Preço: {custo_op['faixa_preco']}")
        linhas.append(f"Frete Grátis: {frete_info['descricao']}")
        
        if custo_frete_rapido:
            linhas.append(f"Custo Frete Rápido Opcional: R$ {custo_frete_rapido['custo']:.2f}")
            linhas.append(f"CUSTO TOTAL (padrão): R$ {custo_total:.2f}")
            linhas.append(f"CUSTO TOTAL (com frete rápido): R$ {custo_total_frete_rapido:.2f}")
        else:
            linhas.append(f"CUSTO TOTAL: R$ {custo_total:.2f}")
        
        return "\n".join(linhas)
    
    def calcular_preco_sugerido(self, custo_produto, frete, peso_kg, 
                                margem_alvo=0.30, impostos=0.18, 
                                publicidade=0.05, outros_custos=0.0):
        """
        Calcula o preço sugerido para atingir uma margem alvo
        
        Args:
            custo_produto: Custo do produto em R$
            frete: Custo de frete em R$
            peso_kg: Peso do produto em kg
            margem_alvo: Margem de lucro desejada (padrão: 30%)
            impostos: Taxa de impostos (padrão: 18%)
            publicidade: Taxa de publicidade (padrão: 5%)
            outros_custos: Outros custos fixos em R$ (padrão: 0)
            
        Returns:
            Dict com cálculo do preço sugerido
        """
        # Esta é uma função iterativa, pois o custo operacional depende do preço
        # Vamos fazer uma aproximação inicial e refinar
        
        # Estimativa inicial (usando custo operacional médio)
        custo_base = custo_produto + frete + outros_custos
        taxa_total_estimada = self.comissao_taxa + impostos + publicidade
        custo_operacional_estimado = 10.0  # Estimativa inicial
        
        preco_estimado = (custo_base + custo_operacional_estimado) / (1 - margem_alvo - taxa_total_estimada)
        
        # Refinar com o custo operacional real
        for _ in range(3):  # 3 iterações devem ser suficientes
            custos = self.calcular_custos_totais(preco_estimado, peso_kg)
            custo_operacional_real = custos["custo_operacional"]["custo"]
            
            preco_estimado = (custo_base + custo_operacional_real) / (1 - margem_alvo - taxa_total_estimada)
        
        # Calcular custos finais
        custos_finais = self.calcular_custos_totais(preco_estimado, peso_kg)
        
        # Calcular lucro e margem real
        custo_total_produto = (
            custo_produto + 
            frete + 
            custos_finais["comissao_valor"] + 
            custos_finais["custo_operacional"]["custo"] +
            (preco_estimado * impostos) +
            (preco_estimado * publicidade) +
            outros_custos
        )
        
        lucro = preco_estimado - custo_total_produto
        margem_real = (lucro / preco_estimado) if preco_estimado > 0 else 0
        
        return {
            "preco_sugerido": preco_estimado,
            "custo_produto": custo_produto,
            "frete": frete,
            "comissao": custos_finais["comissao_valor"],
            "custo_operacional": custos_finais["custo_operacional"]["custo"],
            "impostos": preco_estimado * impostos,
            "publicidade": preco_estimado * publicidade,
            "outros_custos": outros_custos,
            "custo_total": custo_total_produto,
            "lucro": lucro,
            "margem_real": margem_real,
            "margem_alvo": margem_alvo,
            "custos_ml": custos_finais
        }


# Função auxiliar para uso rápido
def calcular_custos_ml_2026(preco, peso_kg, tipo_anuncio="Clássico", oferecer_frete_rapido=False):
    """
    Função auxiliar para calcular custos do ML rapidamente
    
    Args:
        preco: Preço do produto em R$
        peso_kg: Peso do produto em kg
        tipo_anuncio: "Clássico" ou "Premium"
        oferecer_frete_rapido: Se True, calcula custo de frete rápido opcional
        
    Returns:
        Dict com breakdown de custos
    """
    calc = MercadoLivreCalculator2026(tipo_anuncio)
    return calc.calcular_custos_totais(preco, peso_kg, oferecer_frete_rapido)
