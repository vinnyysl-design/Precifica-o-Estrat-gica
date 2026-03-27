"""
Módulo para Calculadora de Precificação V3
Implementa as NOVAS regras do Mercado Livre (Março 2026) com Custo Operacional + Peso
Mantém compatibilidade com Shopee e outros marketplaces
"""

import pandas as pd
import numpy as np
from config import MERCADO_LIVRE_AD_TYPES, SHOPEE_FAIXAS_PRECO
from mercado_livre_calculator_2026 import MercadoLivreCalculator2026
from livros_calculator_2026 import LivrosCalculator2026


class PricingCalculatorV3:
    """Calcula precificação automática com as novas regras do Mercado Livre 2026."""

    def __init__(self, marketplaces, regimes, margem_bruta_alvo, margem_liquida_minima, percent_publicidade, 
                 custo_fixo_operacional=0.0, taxa_devolucao=0.0, categoria="Produtos Comuns"):
        """
        Inicializa a calculadora
        
        Args:
            marketplaces: Dict com configurações de marketplaces
            regimes: Dict com configurações de regimes tributários
            margem_bruta_alvo: Margem bruta alvo (%)
            margem_liquida_minima: Margem líquida mínima (%)
            percent_publicidade: % de publicidade
            custo_fixo_operacional: Custo fixo operacional (%)
            taxa_devolucao: Taxa de devoluções e trocas (%)
            categoria: Categoria do produto ("Produtos Comuns" ou "Livros")
        """
        self.marketplaces = marketplaces
        self.regimes = regimes
        self.margem_bruta_alvo = margem_bruta_alvo
        self.margem_liquida_minima = margem_liquida_minima
        self.percent_publicidade = percent_publicidade
        self.custo_fixo_operacional = custo_fixo_operacional
        self.taxa_devolucao = taxa_devolucao
        self.categoria = categoria

    def calcular_custos_livros(self, preco_venda, peso_kg, tipo_anuncio="Classico", reputacao="verde"):
        """
        Calcula custos para Livros usando as regras especiais
        
        Args:
            preco_venda: Preco de venda em R$
            peso_kg: Peso do livro em kg
            tipo_anuncio: Tipo de anuncio (Classico ou Premium)
            reputacao: Reputacao do vendedor (verde ou amarela)
            
        Returns:
            dict com comissao_percent, custo_operacional, faixa_peso, faixa_preco, info_frete
        """
        livros_calc = LivrosCalculator2026(tipo_anuncio=tipo_anuncio, reputacao=reputacao)
        comissao_percent = livros_calc.comissao_taxa
        
        custo_op_info = livros_calc.calcular_custo_operacional(preco_venda, peso_kg)
        frete_info = livros_calc.verificar_frete_gratis(preco_venda)
        
        return {
            "comissao_percent": comissao_percent,
            "custo_operacional": custo_op_info["custo"],
            "faixa_peso": custo_op_info["faixa_peso"],
            "faixa_preco": custo_op_info["faixa_preco"],
            "info_frete": frete_info["descricao"]
        }

    def calcular_comissao_shopee(self, preco_venda):
        """
        Calcula a comissao e subsidio Pix da Shopee baseado na faixa de preco
        
        Args:
            preco_venda: Preco de venda em R$
            
        Returns:
            dict com comissao_percent, comissao_fixa, subsidio_pix_percent e faixa
        """
        for faixa in SHOPEE_FAIXAS_PRECO:
            if faixa["min"] <= preco_venda <= faixa["max"]:
                return {
                    "comissao_percent": faixa["comissao_percent"],
                    "comissao_fixa": faixa["comissao_fixa"],
                    "subsidio_pix_percent": faixa["subsidio_pix_percent"],
                    "faixa": faixa["descricao"]
                }
        
        # Fallback (nao deve chegar aqui)
        return {
            "comissao_percent": 0.20,
            "comissao_fixa": 4.0,
            "subsidio_pix_percent": 0.0,
            "faixa": "Nao identificada"
        }
    
    def calcular_custos_mercado_livre(self, preco_venda, peso_kg, tipo_anuncio="Clássico"):
        """
        Calcula os custos do Mercado Livre usando as NOVAS regras de 2026
        
        Args:
            preco_venda: Preço de venda em R$
            peso_kg: Peso do produto em kg
            tipo_anuncio: "Clássico" ou "Premium"
            
        Returns:
            dict com comissao_percent, comissao_valor, custo_operacional, 
                 faixa_peso, faixa_preco, info_frete
        """
        calc = MercadoLivreCalculator2026(tipo_anuncio)
        custos = calc.calcular_custos_totais(preco_venda, peso_kg)
        
        return {
            "comissao_percent": custos["comissao_taxa"],
            "comissao_valor": custos["comissao_valor"],
            "custo_operacional": custos["custo_operacional"]["custo"],
            "faixa_peso": custos["custo_operacional"]["faixa_peso"],
            "faixa_preco": custos["custo_operacional"]["faixa_preco"],
            "info_frete": custos["frete_gratis"]["descricao"],
        }
    
    def calcular_curva_abc(self, df_com_faturamento):
        """
        Calcula a Curva ABC baseado no faturamento de cada produto
        
        Args:
            df_com_faturamento: DataFrame com coluna Faturamento calculada
            
        Returns:
            Series com classificacao ABC para cada linha
        """
        # Calcular faturamento total
        faturamento_total = df_com_faturamento['Faturamento'].sum()
        
        # Ordenar por faturamento em ordem decrescente
        df_ordenado = df_com_faturamento.sort_values('Faturamento', ascending=False).reset_index(drop=True)
        
        # Calcular faturamento acumulado
        df_ordenado['Faturamento_Acumulado'] = df_ordenado['Faturamento'].cumsum()
        df_ordenado['Percentual_Acumulado'] = (df_ordenado['Faturamento_Acumulado'] / faturamento_total) * 100
        
        # Classificar em A, B ou C
        def classificar_abc(percentual):
            if percentual <= 80:
                return "A"
            elif percentual <= 95:
                return "B"
            else:
                return "C"
        
        df_ordenado['Curva ABC'] = df_ordenado['Percentual_Acumulado'].apply(classificar_abc)
        
        # Retornar em ordem original
        return df_ordenado[['Curva ABC']].reset_index(drop=True)
    
    def obter_config_marketplace(self, marketplace, tipo_anuncio=""):
        """
        Obtém configuração do marketplace, considerando tipo de anúncio para Mercado Livre
        
        Args:
            marketplace: Nome do marketplace
            tipo_anuncio: Tipo de anúncio (para Mercado Livre: "Clássico" ou "Premium")
            
        Returns:
            Dict com configuração (comissao, custo_fixo)
        """
        # Se é Mercado Livre e tem tipo de anúncio especificado
        if marketplace == "Mercado Livre" and tipo_anuncio and tipo_anuncio in MERCADO_LIVRE_AD_TYPES:
            return MERCADO_LIVRE_AD_TYPES[tipo_anuncio]
        
        # Caso contrário, usar configuração padrão do marketplace
        return self.marketplaces.get(marketplace, {"comissao": 0.0, "custo_fixo": 0.0})

    def calcular_linha(self, sku, descricao, custo_produto, frete, preco_atual, 
                       marketplace, regime_tributario, tipo_anuncio="", peso_kg=0.5):
        """
        Calcula uma linha da Calculadora de Precificação
        
        Args:
            sku: SKU do produto
            descricao: Descrição do produto
            custo_produto: Custo do produto (R$)
            frete: Frete (R$)
            preco_atual: Preço atual (R$)
            marketplace: Nome do marketplace
            regime_tributario: Regime tributário
            tipo_anuncio: Tipo de anúncio (opcional, para Mercado Livre)
            peso_kg: Peso do produto em kg (OBRIGATÓRIO para Mercado Livre)
            
        Returns:
            Dict com todos os cálculos
        """
        # Inicializar variaveis
        custo_operacional_info = {"faixa_peso": "N/A", "faixa_preco": "N/A", "info_frete": "N/A"}
        subsidio_pix = 0.0
        subsidio_pix_info = {"subsidio_pix_percent": 0.0, "faixa": "Nao aplicavel"}
        
        # Calcular comissao e custo operacional baseado no marketplace
        if marketplace == "Shopee":
            # Para Shopee, usar comissao variavel por faixa de preco
            shopee_config = self.calcular_comissao_shopee(preco_atual)
            comissao_percent = shopee_config["comissao_percent"]
            custo_operacional = shopee_config["comissao_fixa"]
            subsidio_pix = preco_atual * shopee_config["subsidio_pix_percent"]
            subsidio_pix_info = {
                "subsidio_pix_percent": shopee_config["subsidio_pix_percent"] * 100,
                "faixa": shopee_config["faixa"]
            }
        elif marketplace == "Mercado Livre":
            # Verificar se eh categoria Livros
            if self.categoria == "Livros":
                # LIVROS: Usar tabela especial de custo operacional
                reputacao = getattr(self, 'reputacao_livros', 'verde')
                livros_custos = self.calcular_custos_livros(preco_atual, peso_kg, tipo_anuncio, reputacao)
                comissao_percent = livros_custos["comissao_percent"]
                custo_operacional = livros_custos["custo_operacional"]
                custo_operacional_info = {
                    "faixa_peso": livros_custos["faixa_peso"],
                    "faixa_preco": livros_custos["faixa_preco"],
                    "info_frete": livros_custos["info_frete"]
                }
            else:
                # NOVAS REGRAS 2026: Usar custo operacional baseado em peso + preco
                ml_custos = self.calcular_custos_mercado_livre(preco_atual, peso_kg, tipo_anuncio)
                comissao_percent = ml_custos["comissao_percent"]
                custo_operacional = ml_custos["custo_operacional"]
                custo_operacional_info = {
                    "faixa_peso": ml_custos["faixa_peso"],
                    "faixa_preco": ml_custos["faixa_preco"],
                    "info_frete": ml_custos["info_frete"]
                }
        else:
            # Para outros marketplaces, usar configuracao padrao
            mp_config = self.obter_config_marketplace(marketplace, tipo_anuncio)
            comissao_percent = mp_config.get("comissao", 0.0)
            custo_operacional = mp_config.get("custo_fixo", 0.0)
        
        # Obter configurações do regime tributário
        regime_config = self.regimes.get(regime_tributario, {})
        impostos_percent = regime_config.get("impostos_encargos", 0.0)
        
        # Calculos
        comissao = preco_atual * comissao_percent
        impostos = preco_atual * impostos_percent
        publicidade = preco_atual * (self.percent_publicidade / 100)
        devoluoes = preco_atual * (self.taxa_devolucao / 100)
        custo_fixo_op_valor = (self.custo_fixo_operacional / 100 * preco_atual)
        
        lucro = (preco_atual - custo_produto - frete - comissao - custo_operacional - 
                impostos - publicidade - devoluoes - custo_fixo_op_valor + subsidio_pix)
        
        margem_bruta = (lucro / preco_atual * 100) if preco_atual > 0 else 0
        
        # Determinar status
        if margem_bruta >= self.margem_bruta_alvo:
            status = "🟢 Saudável"
        elif margem_bruta >= self.margem_liquida_minima:
            status = "🟡 Alerta"
        else:
            status = "🔴 Prejuízo"
        
        # Determinar tipo de anúncio para exibição
        tipo_anuncio_exibicao = tipo_anuncio if tipo_anuncio else "Padrão"
        if marketplace != "Mercado Livre":
            tipo_anuncio_exibicao = "N/A"
        
        return {
            "SKU ou MLB": sku,
            "Titulo": descricao,
            "Peso (kg)": peso_kg if marketplace == "Mercado Livre" else "N/A",
            "Tipo de Anuncio": tipo_anuncio_exibicao,
            "Taxa Comissao %": comissao_percent * 100,
            "Custo Operacional R$": custo_operacional,
            "Faixa Peso": custo_operacional_info["faixa_peso"],
            "Faixa Preco": custo_operacional_info["faixa_preco"],
            "Info Frete": custo_operacional_info["info_frete"],
            "Faixa Shopee": subsidio_pix_info["faixa"],
            "Subsidio Pix %": f"{subsidio_pix_info['subsidio_pix_percent']:.2f}%",
            "Subsidio Pix R$": subsidio_pix,
            "Preco Atual (R$)": preco_atual,
            "Custo Produto": custo_produto,
            "Frete": frete,
            "Comissao R$": comissao,
            "Custo Fixo Op.": self.custo_fixo_operacional,
            "Impostos": impostos,
            "Publicidade": publicidade,
            "Subsidio Pix (Credito)": subsidio_pix,
            "Lucro R$": lucro,
            "Margem Bruta %": margem_bruta,
            "Margem Liquida %": margem_bruta,
            "Status": status,
        }

    def obter_colunas_por_marketplace(self, marketplace):
        """
        Retorna as colunas que devem ser exibidas baseado no marketplace
        
        Args:
            marketplace: Nome do marketplace
            
        Returns:
            Lista de colunas a exibir
        """
        if marketplace == "Mercado Livre":
            # Colunas especificas do Mercado Livre (NOVAS REGRAS 2026)
            return [
                "SKU ou MLB",
                "Titulo",
                "Peso (kg)",
                "Tipo de Anuncio",
                "Taxa Comissao %",
                "Custo Operacional R$",
                "Faixa Peso",
                "Faixa Preco",
                "Info Frete",
                "Preco Atual (R$)",
                "Custo Produto",
                "Frete",
                "Comissao R$",
                "Impostos",
                "Publicidade",
                "Lucro R$",
                "Margem Bruta %",
                "Margem Liquida %",
                "Curva ABC",
                "Status",
            ]
        elif marketplace == "Shopee":
            # Colunas especificas da Shopee
            return [
                "SKU ou MLB",
                "Titulo",
                "Taxa Comissao %",
                "Custo Operacional R$",
                "Faixa Shopee",
                "Subsidio Pix %",
                "Subsidio Pix R$",
                "Preco Atual (R$)",
                "Custo Produto",
                "Frete",
                "Comissao R$",
                "Impostos",
                "Publicidade",
                "Subsidio Pix (Credito)",
                "Lucro R$",
                "Margem Bruta %",
                "Margem Liquida %",
                "Curva ABC",
                "Status",
            ]
        else:
            # Para outros marketplaces, usar colunas comuns
            return [
                "SKU ou MLB",
                "Titulo",
                "Taxa Comissao %",
                "Custo Operacional R$",
                "Preco Atual (R$)",
                "Custo Produto",
                "Frete",
                "Comissao R$",
                "Impostos",
                "Publicidade",
                "Lucro R$",
                "Margem Bruta %",
                "Margem Liquida %",
                "Curva ABC",
                "Status",
            ]

    def calcular_dataframe(self, df, marketplace, regime_tributario):
        """
        Calcula precificação para múltiplas linhas com as novas regras 2026
        
        Args:
            df: DataFrame com colunas: SKU, Descrição, Custo Produto, Frete, Preço Atual, Peso (kg) (obrigatório para ML)
            marketplace: Marketplace selecionado
            regime_tributario: Regime tributário selecionado
                
        Returns:
            DataFrame com cálculos completos
        """
        resultados = []
        
        for _, row in df.iterrows():
            tipo_anuncio = row.get("Tipo de Anúncio", "")
            
            # Para Mercado Livre, peso_kg é obrigatório
            peso_kg = 0.5  # Padrão
            if marketplace == "Mercado Livre":
                # Tentar obter peso numérico primeiro, depois peso em texto
                peso_kg = float(row.get("Peso Numérico", row.get("Peso (kg)", row.get("Peso", 0.5))) or 0.5)
            
            resultado = self.calcular_linha(
                sku=row.get("SKU", ""),
                descricao=row.get("Descrição", ""),
                custo_produto=float(row.get("Custo Produto", 0) or 0),
                frete=float(row.get("Frete", 0) or 0),
                preco_atual=float(row.get("Preço Atual", 0) or 0),
                marketplace=marketplace,
                regime_tributario=regime_tributario,
                tipo_anuncio=tipo_anuncio,
                peso_kg=peso_kg,
            )
            resultados.append(resultado)
        
        df_resultado = pd.DataFrame(resultados)
        
        # Calcular Curva ABC se houver coluna de Quantidade Vendida
        if "Quantidade Vendida" in df.columns:
            # Calcular faturamento (preco_atual * quantidade_vendida)
            df_temp = df.copy()
            df_temp['Faturamento'] = df_temp['Preço Atual'] * df_temp['Quantidade Vendida']
            
            # Calcular Curva ABC
            curva_abc = self.calcular_curva_abc(df_temp)
            df_resultado['Curva ABC'] = curva_abc['Curva ABC']
        
        # Filtrar colunas baseado no marketplace
        colunas_exibir = self.obter_colunas_por_marketplace(marketplace)
        colunas_existentes = [col for col in colunas_exibir if col in df_resultado.columns]
        
        return df_resultado[colunas_existentes]
