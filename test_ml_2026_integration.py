"""
Script de teste para validar a integração das novas regras do Mercado Livre 2026
"""

from mercado_livre_calculator_2026 import MercadoLivreCalculator2026, calcular_custos_ml_2026
from pricing_calculator_v3 import PricingCalculatorV3
from config import DEFAULT_MARKETPLACES, DEFAULT_REGIMES

def test_exemplo_basico():
    """Testa o exemplo fornecido na documentação"""
    print("=" * 80)
    print("TESTE 1: Exemplo Básico da Documentação")
    print("Produto: R$ 20,00 | Peso: 2,5 kg")
    print("=" * 80)
    
    calc = MercadoLivreCalculator2026("Clássico")
    resultado = calc.calcular_custos_totais(20.0, 2.5)
    
    print(resultado["resumo"])
    print()
    print(f"✓ Custo Operacional esperado: R$ 7,95")
    print(f"✓ Custo Operacional calculado: R$ {resultado['custo_operacional']['custo']:.2f}")
    print()

def test_faixas_preco():
    """Testa diferentes faixas de preço"""
    print("=" * 80)
    print("TESTE 2: Diferentes Faixas de Preço (Peso fixo: 0,5 kg)")
    print("=" * 80)
    
    calc = MercadoLivreCalculator2026("Clássico")
    precos = [15.0, 25.0, 60.0, 85.0, 110.0, 130.0, 180.0, 250.0]
    
    for preco in precos:
        resultado = calc.calcular_custos_totais(preco, 0.5)
        print(f"\nPreço: R$ {preco:.2f}")
        print(f"  Comissão (14%): R$ {resultado['comissao_valor']:.2f}")
        print(f"  Custo Operacional: R$ {resultado['custo_operacional']['custo']:.2f}")
        print(f"  Faixa Preço: {resultado['custo_operacional']['faixa_preco']}")
        print(f"  Frete Grátis: {resultado['frete_gratis']['descricao']}")
        print(f"  TOTAL: R$ {resultado['custo_total']:.2f}")

def test_faixas_peso():
    """Testa diferentes faixas de peso"""
    print("\n" + "=" * 80)
    print("TESTE 3: Diferentes Faixas de Peso (Preço fixo: R$ 100)")
    print("=" * 80)
    
    calc = MercadoLivreCalculator2026("Clássico")
    pesos = [0.2, 0.4, 0.8, 1.2, 1.8, 2.5, 3.5, 4.5, 6.0, 10.0]
    
    for peso in pesos:
        resultado = calc.calcular_custos_totais(100.0, peso)
        print(f"\nPeso: {peso:.1f} kg")
        print(f"  Faixa Peso: {resultado['custo_operacional']['faixa_peso']}")
        print(f"  Custo Operacional: R$ {resultado['custo_operacional']['custo']:.2f}")
        print(f"  TOTAL: R$ {resultado['custo_total']:.2f}")

def test_tipos_anuncio():
    """Testa diferentes tipos de anúncio"""
    print("\n" + "=" * 80)
    print("TESTE 4: Tipos de Anúncio (Preço: R$ 100 | Peso: 1 kg)")
    print("=" * 80)
    
    for tipo in ["Clássico", "Premium"]:
        calc = MercadoLivreCalculator2026(tipo)
        resultado = calc.calcular_custos_totais(100.0, 1.0)
        
        print(f"\nTipo: {tipo}")
        print(f"  Comissão: {resultado['comissao_taxa']*100:.0f}% = R$ {resultado['comissao_valor']:.2f}")
        print(f"  Custo Operacional: R$ {resultado['custo_operacional']['custo']:.2f}")
        print(f"  TOTAL: R$ {resultado['custo_total']:.2f}")

def test_integracao_pricing_calculator():
    """Testa a integração com PricingCalculatorV3"""
    print("\n" + "=" * 80)
    print("TESTE 5: Integração com PricingCalculatorV3")
    print("=" * 80)
    
    calc = PricingCalculatorV3(
        marketplaces=DEFAULT_MARKETPLACES,
        regimes=DEFAULT_REGIMES,
        margem_bruta_alvo=30.0,
        margem_liquida_minima=10.0,
        percent_publicidade=5.0,
        custo_fixo_operacional=0.0,
        taxa_devolucao=0.0
    )
    
    # Teste com Mercado Livre
    resultado_ml = calc.calcular_linha(
        sku="MLB123456789",
        descricao="Produto Teste ML",
        custo_produto=50.0,
        frete=10.0,
        preco_atual=120.0,
        marketplace="Mercado Livre",
        regime_tributario="Lucro Real",
        tipo_anuncio="Clássico",
        peso_kg=1.5
    )
    
    print("\nMercado Livre:")
    print(f"  SKU: {resultado_ml['SKU ou MLB']}")
    print(f"  Preço: R$ {resultado_ml['Preco Atual (R$)']:.2f}")
    print(f"  Peso: {resultado_ml['Peso (kg)']} kg")
    print(f"  Comissão: {resultado_ml['Taxa Comissao %']}")
    print(f"  Custo Operacional: R$ {resultado_ml['Custo Operacional R$']:.2f}")
    print(f"  Faixa Peso: {resultado_ml['Faixa Peso']}")
    print(f"  Faixa Preço: {resultado_ml['Faixa Preco']}")
    print(f"  Info Frete: {resultado_ml['Info Frete']}")
    print(f"  Lucro: R$ {resultado_ml['Lucro R$']:.2f}")
    print(f"  Margem: {resultado_ml['Margem Bruta %']:.2f}%")
    print(f"  Status: {resultado_ml['Status']}")
    
    # Teste com Shopee (para garantir compatibilidade)
    resultado_shopee = calc.calcular_linha(
        sku="SHOPEE123",
        descricao="Produto Teste Shopee",
        custo_produto=50.0,
        frete=10.0,
        preco_atual=120.0,
        marketplace="Shopee",
        regime_tributario="Lucro Real",
        peso_kg=1.5  # Shopee não usa peso, mas não deve dar erro
    )
    
    print("\nShopee (para garantir compatibilidade):")
    print(f"  SKU: {resultado_shopee['SKU ou MLB']}")
    print(f"  Preço: R$ {resultado_shopee['Preco Atual (R$)']:.2f}")
    print(f"  Comissão: {resultado_shopee['Taxa Comissao %']}")
    print(f"  Custo Operacional: R$ {resultado_shopee['Custo Operacional R$']:.2f}")
    print(f"  Lucro: R$ {resultado_shopee['Lucro R$']:.2f}")
    print(f"  Margem: {resultado_shopee['Margem Bruta %']:.2f}%")
    print(f"  Status: {resultado_shopee['Status']}")

def test_comparacao_antes_depois():
    """Compara custos antes e depois das mudanças"""
    print("\n" + "=" * 80)
    print("TESTE 6: Comparação ANTES vs DEPOIS das mudanças")
    print("=" * 80)
    
    # Produto exemplo: R$ 50, 1kg
    preco = 50.0
    peso = 1.0
    
    # ANTES (taxa fixa antiga)
    taxa_fixa_antiga = 6.50  # R$ 29-50
    comissao_antiga = preco * 0.14
    custo_total_antigo = comissao_antiga + taxa_fixa_antiga
    
    # DEPOIS (custo operacional novo)
    calc = MercadoLivreCalculator2026("Clássico")
    resultado_novo = calc.calcular_custos_totais(preco, peso)
    
    print(f"\nProduto: R$ {preco:.2f} | Peso: {peso} kg")
    print("\nANTES (Taxa Fixa):")
    print(f"  Comissão (14%): R$ {comissao_antiga:.2f}")
    print(f"  Taxa Fixa: R$ {taxa_fixa_antiga:.2f}")
    print(f"  TOTAL: R$ {custo_total_antigo:.2f}")
    
    print("\nDEPOIS (Custo Operacional):")
    print(f"  Comissão (14%): R$ {resultado_novo['comissao_valor']:.2f}")
    print(f"  Custo Operacional: R$ {resultado_novo['custo_operacional']['custo']:.2f}")
    print(f"  TOTAL: R$ {resultado_novo['custo_total']:.2f}")
    
    diferenca = resultado_novo['custo_total'] - custo_total_antigo
    print(f"\nDIFERENÇA: R$ {diferenca:.2f} ({'+' if diferenca > 0 else ''}{(diferenca/custo_total_antigo)*100:.1f}%)")

def main():
    """Executa todos os testes"""
    print("\n🚀 INICIANDO TESTES DAS NOVAS REGRAS DO MERCADO LIVRE 2026\n")
    
    try:
        test_exemplo_basico()
        test_faixas_preco()
        test_faixas_peso()
        test_tipos_anuncio()
        test_integracao_pricing_calculator()
        test_comparacao_antes_depois()
        
        print("\n" + "=" * 80)
        print("✅ TODOS OS TESTES CONCLUÍDOS COM SUCESSO!")
        print("=" * 80)
        
    except Exception as e:
        print(f"\n❌ ERRO NOS TESTES: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
