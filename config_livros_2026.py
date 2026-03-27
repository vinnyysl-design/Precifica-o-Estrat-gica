"""
Configuração de Custo Operacional para Livros - Março 2026
Tabela especial com valores diferentes para a categoria de Livros
"""

# Faixas de peso para Livros (29 faixas)
LIVROS_FAIXAS_PESO = [
    {"min": 0, "max": 0.3, "label": "Até 0,3 kg"},
    {"min": 0.3, "max": 0.5, "label": "De 0,3 a 0,5 kg"},
    {"min": 0.5, "max": 1, "label": "De 0,5 a 1 kg"},
    {"min": 1, "max": 1.5, "label": "De 1 a 1,5 kg"},
    {"min": 1.5, "max": 2, "label": "De 1,5 a 2 kg"},
    {"min": 2, "max": 3, "label": "De 2 a 3 kg"},
    {"min": 3, "max": 4, "label": "De 3 a 4 kg"},
    {"min": 4, "max": 5, "label": "De 4 a 5 kg"},
    {"min": 5, "max": 6, "label": "De 5 a 6 kg"},
    {"min": 6, "max": 7, "label": "De 6 a 7 kg"},
    {"min": 7, "max": 8, "label": "De 7 a 8 kg"},
    {"min": 8, "max": 9, "label": "De 8 a 9 kg"},
    {"min": 9, "max": 11, "label": "De 9 a 11 kg"},
    {"min": 11, "max": 13, "label": "De 11 a 13 kg"},
    {"min": 13, "max": 15, "label": "De 13 a 15 kg"},
    {"min": 15, "max": 17, "label": "De 15 a 17 kg"},
    {"min": 17, "max": 20, "label": "De 17 a 20 kg"},
    {"min": 20, "max": 25, "label": "De 20 a 25 kg"},
    {"min": 25, "max": 30, "label": "De 25 a 30 kg"},
    {"min": 30, "max": 40, "label": "De 30 a 40 kg"},
    {"min": 40, "max": 50, "label": "De 40 a 50 kg"},
    {"min": 50, "max": 60, "label": "De 50 a 60 kg"},
    {"min": 60, "max": 70, "label": "De 60 a 70 kg"},
    {"min": 70, "max": 80, "label": "De 70 a 80 kg"},
    {"min": 80, "max": 90, "label": "De 80 a 90 kg"},
    {"min": 90, "max": 100, "label": "De 90 a 100 kg"},
    {"min": 100, "max": 125, "label": "De 100 a 125 kg"},
    {"min": 125, "max": 150, "label": "De 125 a 150 kg"},
    {"min": 150, "max": float('inf'), "label": "Mais de 150 kg"},
]

# Faixas de preço para Livros (8 faixas)
LIVROS_FAIXAS_PRECO = [
    {"min": 0, "max": 18.99, "label": "R$ 0 a R$ 18,99"},
    {"min": 19, "max": 48.99, "label": "R$ 19 a R$ 48,99"},
    {"min": 49, "max": 78.99, "label": "R$ 49 a R$ 78,99"},
    {"min": 79, "max": 99.99, "label": "R$ 79 a R$ 99,99"},
    {"min": 100, "max": 119.99, "label": "R$ 100 a R$ 119,99"},
    {"min": 120, "max": 149.99, "label": "R$ 120 a R$ 149,99"},
    {"min": 150, "max": 199.99, "label": "R$ 150 a R$ 199,99"},
    {"min": 200, "max": float('inf'), "label": "A partir de R$ 200"},
]

# Tabela de Custo Operacional para Livros (29 x 8)
# Índices: [faixa_peso][faixa_preco]
LIVROS_CUSTO_OPERACIONAL = [
    [2.83, 3.28, 3.88, 12.35, 14.35, 16.45, 18.45, 20.95],      # Até 0,3 kg
    [2.98, 3.33, 3.93, 13.25, 15.45, 17.65, 19.85, 22.55],      # De 0,3 a 0,5 kg
    [3.03, 3.38, 3.98, 13.85, 16.15, 18.45, 20.75, 23.65],      # De 0,5 a 1 kg
    [3.08, 3.43, 4.03, 14.15, 16.45, 18.85, 21.15, 24.65],      # De 1 a 1,5 kg
    [3.13, 3.48, 4.08, 14.45, 16.85, 19.25, 21.65, 24.65],      # De 1,5 a 2 kg
    [3.18, 3.98, 4.28, 15.75, 18.35, 21.05, 23.65, 26.25],      # De 2 a 3 kg
    [3.23, 4.08, 4.48, 17.05, 19.85, 22.65, 25.55, 28.35],      # De 3 a 4 kg
    [3.28, 4.18, 4.88, 18.45, 21.55, 24.65, 27.75, 30.75],      # De 4 a 5 kg
    [3.33, 4.28, 4.98, 25.45, 28.55, 32.65, 35.75, 39.75],      # De 5 a 6 kg
    [3.38, 4.38, 5.08, 27.05, 31.05, 36.05, 40.05, 44.05],      # De 6 a 7 kg
    [3.43, 4.48, 5.18, 28.85, 33.65, 38.45, 43.25, 48.05],      # De 7 a 8 kg
    [3.48, 4.58, 5.28, 29.65, 34.55, 39.55, 44.45, 49.35],      # De 8 a 9 kg
    [3.53, 4.78, 5.48, 41.25, 48.05, 54.95, 61.75, 68.65],      # De 9 a 11 kg
    [3.58, 4.98, 5.68, 42.15, 49.25, 56.25, 63.25, 70.25],      # De 11 a 13 kg
    [3.63, 5.08, 5.78, 45.05, 52.45, 59.95, 67.45, 74.95],      # De 13 a 15 kg
    [3.68, 5.18, 5.88, 48.55, 56.05, 63.55, 70.75, 78.65],      # De 15 a 17 kg
    [3.73, 5.28, 5.98, 54.75, 63.85, 72.95, 82.05, 91.15],      # De 17 a 20 kg
    [3.83, 5.48, 6.08, 64.05, 75.05, 84.75, 95.35, 105.95],     # De 20 a 25 kg
    [3.88, 5.58, 6.18, 65.95, 75.45, 85.55, 96.25, 106.95],     # De 25 a 30 kg
    [3.93, 5.68, 6.28, 67.75, 78.95, 88.95, 99.15, 107.05],     # De 30 a 40 kg
    [3.98, 5.78, 6.38, 70.25, 81.05, 92.05, 102.55, 110.75],    # De 40 a 50 kg
    [4.03, 5.88, 6.48, 74.95, 86.45, 98.15, 109.35, 118.15],    # De 50 a 60 kg
    [4.08, 5.98, 6.58, 80.25, 92.95, 105.05, 117.15, 126.55],   # De 60 a 70 kg
    [4.13, 6.08, 6.68, 83.95, 97.05, 109.85, 122.45, 132.25],   # De 70 a 80 kg
    [4.18, 6.18, 6.78, 93.25, 107.45, 122.05, 136.05, 146.95],  # De 80 a 90 kg
    [4.23, 6.28, 6.88, 106.55, 123.95, 139.55, 155.55, 167.95], # De 90 a 100 kg
    [4.28, 6.37, 6.98, 119.25, 138.05, 156.05, 173.95, 187.95], # De 100 a 125 kg
    [4.33, 6.37, 7.07, 126.55, 146.15, 165.65, 184.65, 199.45], # De 125 a 150 kg
    [4.38, 6.37, 7.17, 166.15, 192.45, 217.55, 242.55, 261.95], # Mais de 150 kg
]

def encontrar_faixa_peso_livro(peso_kg):
    """
    Encontra a faixa de peso para Livros
    
    Args:
        peso_kg: Peso em kg
        
    Returns:
        Dict com informações da faixa
    """
    for i, faixa in enumerate(LIVROS_FAIXAS_PESO):
        if faixa["min"] <= peso_kg < faixa["max"]:
            return {"index": i, "label": faixa["label"]}
    return {"index": len(LIVROS_FAIXAS_PESO) - 1, "label": LIVROS_FAIXAS_PESO[-1]["label"]}

def encontrar_faixa_preco_livro(preco):
    """
    Encontra a faixa de preço para Livros
    
    Args:
        preco: Preço em R$
        
    Returns:
        Dict com informações da faixa
    """
    for i, faixa in enumerate(LIVROS_FAIXAS_PRECO):
        if faixa["min"] <= preco <= faixa["max"]:
            return {"index": i, "label": faixa["label"]}
    return {"index": len(LIVROS_FAIXAS_PRECO) - 1, "label": LIVROS_FAIXAS_PRECO[-1]["label"]}

def calcular_custo_operacional_livro(preco, peso_kg):
    """
    Calcula o custo operacional para Livros
    
    Args:
        preco: Preço do produto em R$
        peso_kg: Peso do produto em kg
        
    Returns:
        Float com o custo operacional em R$
    """
    faixa_peso = encontrar_faixa_peso_livro(peso_kg)
    faixa_preco = encontrar_faixa_preco_livro(preco)
    
    idx_peso = faixa_peso["index"]
    idx_preco = faixa_preco["index"]
    
    return LIVROS_CUSTO_OPERACIONAL[idx_peso][idx_preco]

# Regras especiais para Livros (mencionadas na planilha)
LIVROS_REGRAS_ESPECIAIS = {
    "ate_18_99": 3.00,      # Até R$ 18,99, você pagará R$ 3,00
    "19_a_48_99": 3.50,     # Entre R$ 19 e R$ 48,99, você paga R$ 3,50
    "49_a_78_99": 4.50,     # Entre R$ 49 e R$ 78,99, você paga R$ 4,50
}

def calcular_custo_fixo_adicional_livro(preco):
    """
    Calcula o custo fixo ADICIONAL para Livros baseado na faixa de preco
    Este custo eh SOMADO ao custo operacional da tabela
    
    Args:
        preco: Preco do livro em R$
        
    Returns:
        Float com o custo fixo adicional em R$
    """
    if preco <= 18.99:
        return 3.00
    elif preco <= 48.99:
        return 3.50
    elif preco <= 78.99:
        return 4.50
    else:
        # Acima de R$ 78,99, nao ha custo fixo adicional mencionado
        return 0.0
