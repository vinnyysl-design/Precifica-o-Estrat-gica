# Atualização: Novas Regras do Mercado Livre (Março 2026)

## 📋 Resumo das Mudanças

O Mercado Livre implementou novas regras de custos a partir de **02 de março de 2026**, substituindo o modelo de **Taxa Fixa** pelo modelo de **Custo Operacional baseado em Peso + Preço**.

## 🔄 O Que Mudou

### ❌ REMOVIDO
- **Taxa Fixa**: Valores fixos de R$ 6,25 a R$ 6,75 não existem mais

### ✅ ADICIONADO
- **Custo Operacional**: Baseado em **peso do produto** + **faixa de preço**
- **29 faixas de peso**: De "Até 0,3 kg" até "Mais de 150 kg"
- **8 faixas de preço**: De "R$ 0 a R$ 18,99" até "A partir de R$ 200"

## 📊 Como Funciona Agora

### Custo Operacional
O custo operacional é aplicado a **TODOS os produtos**, independente de quem paga o frete. O valor é determinado por:

1. **Peso do produto** (29 faixas)
2. **Preço do produto** (8 faixas)

**Exemplo**: Produto de R$ 20 com 2,5 kg
- Faixa de peso: "De 2 a 3 kg"
- Faixa de preço: "R$ 19 a R$ 48,99"
- **Custo Operacional: R$ 7,95**

### Frete Grátis

| Faixa de Preço | Tipo de Frete | Observação |
|----------------|---------------|------------|
| Abaixo de R$ 19 | Sem frete grátis | Cliente paga o frete |
| R$ 19 a R$ 78,99 | Frete grátis PADRÃO | Oferecido pelo ML, sem custo extra |
| A partir de R$ 79 | Frete grátis RÁPIDO | Obrigatório |

**Opcional**: Produtos abaixo de R$ 79 podem optar por oferecer frete grátis rápido (custo adicional).

## 💻 Arquivos Criados/Atualizados

### Novos Arquivos

1. **`config_ml_2026.py`**
   - Todas as tabelas de custo operacional
   - Tabela de frete grátis rápido opcional
   - Funções auxiliares para busca de faixas

2. **`mercado_livre_calculator_2026.py`**
   - Classe `MercadoLivreCalculator2026`
   - Cálculo de comissão (14% Clássico / 19% Premium)
   - Cálculo de custo operacional por peso + preço
   - Verificação de tipo de frete grátis
   - Cálculo de preço sugerido

3. **`pricing_calculator_v3.py`**
   - Versão atualizada do `PricingCalculatorV2`
   - Integra as novas regras do ML
   - Mantém compatibilidade com Shopee e outros marketplaces
   - **Adiciona campo obrigatório**: `peso_kg` para Mercado Livre

4. **`test_ml_2026_integration.py`**
   - Testes completos das novas regras
   - Validação de faixas de peso e preço
   - Comparação antes vs depois
   - Integração com `PricingCalculatorV3`

## 🚀 Como Usar

### Exemplo Básico

```python
from mercado_livre_calculator_2026 import MercadoLivreCalculator2026

# Criar calculadora
calc = MercadoLivreCalculator2026("Clássico")

# Calcular custos
resultado = calc.calcular_custos_totais(preco=120.0, peso_kg=1.5)

print(f"Comissão: R$ {resultado['comissao_valor']:.2f}")
print(f"Custo Operacional: R$ {resultado['custo_operacional']['custo']:.2f}")
print(f"Total: R$ {resultado['custo_total']:.2f}")
```

### Integração com PricingCalculatorV3

```python
from pricing_calculator_v3 import PricingCalculatorV3
from config import DEFAULT_MARKETPLACES, DEFAULT_REGIMES

calc = PricingCalculatorV3(
    marketplaces=DEFAULT_MARKETPLACES,
    regimes=DEFAULT_REGIMES,
    margem_bruta_alvo=30.0,
    margem_liquida_minima=10.0,
    percent_publicidade=5.0
)

# IMPORTANTE: peso_kg é OBRIGATÓRIO para Mercado Livre
resultado = calc.calcular_linha(
    sku="MLB123456789",
    descricao="Produto Teste",
    custo_produto=50.0,
    frete=10.0,
    preco_atual=120.0,
    marketplace="Mercado Livre",
    regime_tributario="Lucro Real",
    tipo_anuncio="Clássico",
    peso_kg=1.5  # OBRIGATÓRIO!
)
```

## 📈 Comparação: Antes vs Depois

### Exemplo: Produto R$ 50 com 1 kg

**ANTES (Taxa Fixa)**
- Comissão (14%): R$ 7,00
- Taxa Fixa: R$ 6,50
- **Total: R$ 13,50**

**DEPOIS (Custo Operacional)**
- Comissão (14%): R$ 7,00
- Custo Operacional: R$ 7,95
- **Total: R$ 14,95**

**Diferença: +R$ 1,45 (+10,7%)**

## ⚠️ Pontos de Atenção

### Para Desenvolvedores

1. **Campo Peso Obrigatório**: Ao usar `PricingCalculatorV3` com Mercado Livre, o campo `peso_kg` é obrigatório
2. **Compatibilidade**: Shopee e outros marketplaces continuam funcionando normalmente
3. **Testes**: Execute `python3 test_ml_2026_integration.py` para validar

### Para Usuários

1. **Produtos Leves**: Podem ter custos menores que antes
2. **Produtos Pesados**: Terão custos significativamente maiores
3. **Produtos Caros**: Custo operacional aumenta com o preço
4. **Frete Grátis**: A partir de R$ 79 é obrigatório oferecer frete grátis rápido

## 📚 Referências

- [Documentação Oficial do Mercado Livre](https://www.mercadolivre.com.br/ajuda/prueba-nueva-tabla-seller_48392)
- Válido para: Produtos novos enviados por Envios Full, Coleta e Agências
- Regiões: Todas as regiões do Brasil

## 🧪 Executar Testes

```bash
cd /home/ubuntu/Precifica-o
python3 test_ml_2026_integration.py
```

## 📝 Notas de Versão

**Versão**: 3.0  
**Data**: Março 2026  
**Autor**: Carblue Team  
**Status**: ✅ Implementado e Testado

---

**Desenvolvido para facilitar a precificação inteligente no Mercado Livre** 🚀
