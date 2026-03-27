"""
Configurações das Novas Regras de Custos do Mercado Livre (Março 2026)
Substitui o modelo de Taxa Fixa pelo modelo de Custo Operacional + Custo por Peso
"""

# ============================================================================
# NOVAS TABELAS DE CUSTO OPERACIONAL (Março 2026)
# ============================================================================

# Custo Operacional para produtos enviados por Envios Full, Coleta e Agências
# Aplicado a TODOS os produtos, independente do preço
# Baseado em PESO + FAIXA DE PREÇO

MERCADO_LIVRE_CUSTO_OPERACIONAL_2026 = {
    # Faixa de peso: Até 0,3 kg
    "Até 0,3 kg": [
        {"preco_min": 0.0, "preco_max": 18.99, "custo": 5.65},
        {"preco_min": 19.0, "preco_max": 48.99, "custo": 6.55},
        {"preco_min": 49.0, "preco_max": 78.99, "custo": 7.75},
        {"preco_min": 79.0, "preco_max": 99.99, "custo": 12.35},
        {"preco_min": 100.0, "preco_max": 119.99, "custo": 14.35},
        {"preco_min": 120.0, "preco_max": 149.99, "custo": 16.45},
        {"preco_min": 150.0, "preco_max": 199.99, "custo": 18.45},
        {"preco_min": 200.0, "preco_max": float('inf'), "custo": 20.95},
    ],
    # Faixa de peso: De 0,3 a 0,5 kg
    "De 0,3 a 0,5 kg": [
        {"preco_min": 0.0, "preco_max": 18.99, "custo": 5.95},
        {"preco_min": 19.0, "preco_max": 48.99, "custo": 6.65},
        {"preco_min": 49.0, "preco_max": 78.99, "custo": 7.85},
        {"preco_min": 79.0, "preco_max": 99.99, "custo": 13.25},
        {"preco_min": 100.0, "preco_max": 119.99, "custo": 15.45},
        {"preco_min": 120.0, "preco_max": 149.99, "custo": 17.65},
        {"preco_min": 150.0, "preco_max": 199.99, "custo": 19.85},
        {"preco_min": 200.0, "preco_max": float('inf'), "custo": 22.55},
    ],
    # Faixa de peso: De 0,5 a 1 kg
    "De 0,5 a 1 kg": [
        {"preco_min": 0.0, "preco_max": 18.99, "custo": 6.05},
        {"preco_min": 19.0, "preco_max": 48.99, "custo": 6.75},
        {"preco_min": 49.0, "preco_max": 78.99, "custo": 7.95},
        {"preco_min": 79.0, "preco_max": 99.99, "custo": 13.85},
        {"preco_min": 100.0, "preco_max": 119.99, "custo": 16.15},
        {"preco_min": 120.0, "preco_max": 149.99, "custo": 18.45},
        {"preco_min": 150.0, "preco_max": 199.99, "custo": 20.75},
        {"preco_min": 200.0, "preco_max": float('inf'), "custo": 23.65},
    ],
    # Faixa de peso: De 1 a 1,5 kg
    "De 1 a 1,5 kg": [
        {"preco_min": 0.0, "preco_max": 18.99, "custo": 6.15},
        {"preco_min": 19.0, "preco_max": 48.99, "custo": 6.85},
        {"preco_min": 49.0, "preco_max": 78.99, "custo": 8.05},
        {"preco_min": 79.0, "preco_max": 99.99, "custo": 14.15},
        {"preco_min": 100.0, "preco_max": 119.99, "custo": 16.45},
        {"preco_min": 120.0, "preco_max": 149.99, "custo": 18.85},
        {"preco_min": 150.0, "preco_max": 199.99, "custo": 21.15},
        {"preco_min": 200.0, "preco_max": float('inf'), "custo": 24.65},
    ],
    # Faixa de peso: De 1,5 a 2 kg
    "De 1,5 a 2 kg": [
        {"preco_min": 0.0, "preco_max": 18.99, "custo": 6.25},
        {"preco_min": 19.0, "preco_max": 48.99, "custo": 6.95},
        {"preco_min": 49.0, "preco_max": 78.99, "custo": 8.15},
        {"preco_min": 79.0, "preco_max": 99.99, "custo": 14.45},
        {"preco_min": 100.0, "preco_max": 119.99, "custo": 16.85},
        {"preco_min": 120.0, "preco_max": 149.99, "custo": 19.25},
        {"preco_min": 150.0, "preco_max": 199.99, "custo": 21.65},
        {"preco_min": 200.0, "preco_max": float('inf'), "custo": 24.65},
    ],
    # Faixa de peso: De 2 a 3 kg
    "De 2 a 3 kg": [
        {"preco_min": 0.0, "preco_max": 18.99, "custo": 6.35},
        {"preco_min": 19.0, "preco_max": 48.99, "custo": 7.95},
        {"preco_min": 49.0, "preco_max": 78.99, "custo": 8.55},
        {"preco_min": 79.0, "preco_max": 99.99, "custo": 15.75},
        {"preco_min": 100.0, "preco_max": 119.99, "custo": 18.35},
        {"preco_min": 120.0, "preco_max": 149.99, "custo": 21.05},
        {"preco_min": 150.0, "preco_max": 199.99, "custo": 23.65},
        {"preco_min": 200.0, "preco_max": float('inf'), "custo": 26.25},
    ],
    # Faixa de peso: De 3 a 4 kg
    "De 3 a 4 kg": [
        {"preco_min": 0.0, "preco_max": 18.99, "custo": 6.45},
        {"preco_min": 19.0, "preco_max": 48.99, "custo": 8.15},
        {"preco_min": 49.0, "preco_max": 78.99, "custo": 8.95},
        {"preco_min": 79.0, "preco_max": 99.99, "custo": 17.05},
        {"preco_min": 100.0, "preco_max": 119.99, "custo": 19.85},
        {"preco_min": 120.0, "preco_max": 149.99, "custo": 22.65},
        {"preco_min": 150.0, "preco_max": 199.99, "custo": 25.55},
        {"preco_min": 200.0, "preco_max": float('inf'), "custo": 28.35},
    ],
    # Faixa de peso: De 4 a 5 kg
    "De 4 a 5 kg": [
        {"preco_min": 0.0, "preco_max": 18.99, "custo": 6.55},
        {"preco_min": 19.0, "preco_max": 48.99, "custo": 8.35},
        {"preco_min": 49.0, "preco_max": 78.99, "custo": 9.75},
        {"preco_min": 79.0, "preco_max": 99.99, "custo": 18.45},
        {"preco_min": 100.0, "preco_max": 119.99, "custo": 21.55},
        {"preco_min": 120.0, "preco_max": 149.99, "custo": 24.65},
        {"preco_min": 150.0, "preco_max": 199.99, "custo": 27.75},
        {"preco_min": 200.0, "preco_max": float('inf'), "custo": 30.75},
    ],
    # Faixa de peso: De 5 a 6 kg
    "De 5 a 6 kg": [
        {"preco_min": 0.0, "preco_max": 18.99, "custo": 6.65},
        {"preco_min": 19.0, "preco_max": 48.99, "custo": 8.55},
        {"preco_min": 49.0, "preco_max": 78.99, "custo": 9.95},
        {"preco_min": 79.0, "preco_max": 99.99, "custo": 25.45},
        {"preco_min": 100.0, "preco_max": 119.99, "custo": 28.55},
        {"preco_min": 120.0, "preco_max": 149.99, "custo": 32.65},
        {"preco_min": 150.0, "preco_max": 199.99, "custo": 35.75},
        {"preco_min": 200.0, "preco_max": float('inf'), "custo": 39.75},
    ],
    # Faixa de peso: De 6 a 7 kg
    "De 6 a 7 kg": [
        {"preco_min": 0.0, "preco_max": 18.99, "custo": 6.75},
        {"preco_min": 19.0, "preco_max": 48.99, "custo": 8.75},
        {"preco_min": 49.0, "preco_max": 78.99, "custo": 10.15},
        {"preco_min": 79.0, "preco_max": 99.99, "custo": 27.05},
        {"preco_min": 100.0, "preco_max": 119.99, "custo": 31.05},
        {"preco_min": 120.0, "preco_max": 149.99, "custo": 36.05},
        {"preco_min": 150.0, "preco_max": 199.99, "custo": 40.05},
        {"preco_min": 200.0, "preco_max": float('inf'), "custo": 44.05},
    ],
    # Faixa de peso: De 7 a 8 kg
    "De 7 a 8 kg": [
        {"preco_min": 0.0, "preco_max": 18.99, "custo": 6.85},
        {"preco_min": 19.0, "preco_max": 48.99, "custo": 8.95},
        {"preco_min": 49.0, "preco_max": 78.99, "custo": 10.35},
        {"preco_min": 79.0, "preco_max": 99.99, "custo": 28.85},
        {"preco_min": 100.0, "preco_max": 119.99, "custo": 33.65},
        {"preco_min": 120.0, "preco_max": 149.99, "custo": 38.45},
        {"preco_min": 150.0, "preco_max": 199.99, "custo": 43.25},
        {"preco_min": 200.0, "preco_max": float('inf'), "custo": 48.05},
    ],
    # Faixa de peso: De 8 a 9 kg
    "De 8 a 9 kg": [
        {"preco_min": 0.0, "preco_max": 18.99, "custo": 6.95},
        {"preco_min": 19.0, "preco_max": 48.99, "custo": 9.15},
        {"preco_min": 49.0, "preco_max": 78.99, "custo": 10.55},
        {"preco_min": 79.0, "preco_max": 99.99, "custo": 29.65},
        {"preco_min": 100.0, "preco_max": 119.99, "custo": 34.55},
        {"preco_min": 120.0, "preco_max": 149.99, "custo": 39.55},
        {"preco_min": 150.0, "preco_max": 199.99, "custo": 44.45},
        {"preco_min": 200.0, "preco_max": float('inf'), "custo": 49.35},
    ],
    # Faixa de peso: De 9 a 11 kg
    "De 9 a 11 kg": [
        {"preco_min": 0.0, "preco_max": 18.99, "custo": 7.05},
        {"preco_min": 19.0, "preco_max": 48.99, "custo": 9.55},
        {"preco_min": 49.0, "preco_max": 78.99, "custo": 10.95},
        {"preco_min": 79.0, "preco_max": 99.99, "custo": 41.25},
        {"preco_min": 100.0, "preco_max": 119.99, "custo": 48.05},
        {"preco_min": 120.0, "preco_max": 149.99, "custo": 54.95},
        {"preco_min": 150.0, "preco_max": 199.99, "custo": 61.75},
        {"preco_min": 200.0, "preco_max": float('inf'), "custo": 68.65},
    ],
    # Faixa de peso: De 11 a 13 kg
    "De 11 a 13 kg": [
        {"preco_min": 0.0, "preco_max": 18.99, "custo": 7.15},
        {"preco_min": 19.0, "preco_max": 48.99, "custo": 9.95},
        {"preco_min": 49.0, "preco_max": 78.99, "custo": 11.35},
        {"preco_min": 79.0, "preco_max": 99.99, "custo": 42.15},
        {"preco_min": 100.0, "preco_max": 119.99, "custo": 49.25},
        {"preco_min": 120.0, "preco_max": 149.99, "custo": 56.25},
        {"preco_min": 150.0, "preco_max": 199.99, "custo": 63.25},
        {"preco_min": 200.0, "preco_max": float('inf'), "custo": 70.25},
    ],
    # Faixa de peso: De 13 a 15 kg
    "De 13 a 15 kg": [
        {"preco_min": 0.0, "preco_max": 18.99, "custo": 7.25},
        {"preco_min": 19.0, "preco_max": 48.99, "custo": 10.15},
        {"preco_min": 49.0, "preco_max": 78.99, "custo": 11.55},
        {"preco_min": 79.0, "preco_max": 99.99, "custo": 45.05},
        {"preco_min": 100.0, "preco_max": 119.99, "custo": 52.45},
        {"preco_min": 120.0, "preco_max": 149.99, "custo": 59.95},
        {"preco_min": 150.0, "preco_max": 199.99, "custo": 67.45},
        {"preco_min": 200.0, "preco_max": float('inf'), "custo": 74.95},
    ],
    # Faixa de peso: De 15 a 17 kg
    "De 15 a 17 kg": [
        {"preco_min": 0.0, "preco_max": 18.99, "custo": 7.35},
        {"preco_min": 19.0, "preco_max": 48.99, "custo": 10.35},
        {"preco_min": 49.0, "preco_max": 78.99, "custo": 11.75},
        {"preco_min": 79.0, "preco_max": 99.99, "custo": 48.55},
        {"preco_min": 100.0, "preco_max": 119.99, "custo": 56.05},
        {"preco_min": 120.0, "preco_max": 149.99, "custo": 63.55},
        {"preco_min": 150.0, "preco_max": 199.99, "custo": 70.75},
        {"preco_min": 200.0, "preco_max": float('inf'), "custo": 78.65},
    ],
    # Faixa de peso: De 17 a 20 kg
    "De 17 a 20 kg": [
        {"preco_min": 0.0, "preco_max": 18.99, "custo": 7.45},
        {"preco_min": 19.0, "preco_max": 48.99, "custo": 10.55},
        {"preco_min": 49.0, "preco_max": 78.99, "custo": 11.95},
        {"preco_min": 79.0, "preco_max": 99.99, "custo": 54.75},
        {"preco_min": 100.0, "preco_max": 119.99, "custo": 63.85},
        {"preco_min": 120.0, "preco_max": 149.99, "custo": 72.95},
        {"preco_min": 150.0, "preco_max": 199.99, "custo": 82.05},
        {"preco_min": 200.0, "preco_max": float('inf'), "custo": 91.15},
    ],
    # Faixa de peso: De 20 a 25 kg
    "De 20 a 25 kg": [
        {"preco_min": 0.0, "preco_max": 18.99, "custo": 7.65},
        {"preco_min": 19.0, "preco_max": 48.99, "custo": 10.95},
        {"preco_min": 49.0, "preco_max": 78.99, "custo": 12.15},
        {"preco_min": 79.0, "preco_max": 99.99, "custo": 64.05},
        {"preco_min": 100.0, "preco_max": 119.99, "custo": 75.05},
        {"preco_min": 120.0, "preco_max": 149.99, "custo": 84.75},
        {"preco_min": 150.0, "preco_max": 199.99, "custo": 95.35},
        {"preco_min": 200.0, "preco_max": float('inf'), "custo": 105.95},
    ],
    # Faixa de peso: De 25 a 30 kg
    "De 25 a 30 kg": [
        {"preco_min": 0.0, "preco_max": 18.99, "custo": 7.75},
        {"preco_min": 19.0, "preco_max": 48.99, "custo": 11.15},
        {"preco_min": 49.0, "preco_max": 78.99, "custo": 12.35},
        {"preco_min": 79.0, "preco_max": 99.99, "custo": 65.95},
        {"preco_min": 100.0, "preco_max": 119.99, "custo": 75.45},
        {"preco_min": 120.0, "preco_max": 149.99, "custo": 85.55},
        {"preco_min": 150.0, "preco_max": 199.99, "custo": 96.25},
        {"preco_min": 200.0, "preco_max": float('inf'), "custo": 106.95},
    ],
    # Faixa de peso: De 30 a 40 kg
    "De 30 a 40 kg": [
        {"preco_min": 0.0, "preco_max": 18.99, "custo": 7.85},
        {"preco_min": 19.0, "preco_max": 48.99, "custo": 11.35},
        {"preco_min": 49.0, "preco_max": 78.99, "custo": 12.55},
        {"preco_min": 79.0, "preco_max": 99.99, "custo": 67.75},
        {"preco_min": 100.0, "preco_max": 119.99, "custo": 78.95},
        {"preco_min": 120.0, "preco_max": 149.99, "custo": 88.95},
        {"preco_min": 150.0, "preco_max": 199.99, "custo": 99.15},
        {"preco_min": 200.0, "preco_max": float('inf'), "custo": 107.05},
    ],
    # Faixa de peso: De 40 a 50 kg
    "De 40 a 50 kg": [
        {"preco_min": 0.0, "preco_max": 18.99, "custo": 7.95},
        {"preco_min": 19.0, "preco_max": 48.99, "custo": 11.55},
        {"preco_min": 49.0, "preco_max": 78.99, "custo": 12.75},
        {"preco_min": 79.0, "preco_max": 99.99, "custo": 70.25},
        {"preco_min": 100.0, "preco_max": 119.99, "custo": 81.05},
        {"preco_min": 120.0, "preco_max": 149.99, "custo": 92.05},
        {"preco_min": 150.0, "preco_max": 199.99, "custo": 102.55},
        {"preco_min": 200.0, "preco_max": float('inf'), "custo": 110.75},
    ],
    # Faixa de peso: De 50 a 60 kg
    "De 50 a 60 kg": [
        {"preco_min": 0.0, "preco_max": 18.99, "custo": 8.05},
        {"preco_min": 19.0, "preco_max": 48.99, "custo": 11.75},
        {"preco_min": 49.0, "preco_max": 78.99, "custo": 12.95},
        {"preco_min": 79.0, "preco_max": 99.99, "custo": 74.95},
        {"preco_min": 100.0, "preco_max": 119.99, "custo": 86.45},
        {"preco_min": 120.0, "preco_max": 149.99, "custo": 98.15},
        {"preco_min": 150.0, "preco_max": 199.99, "custo": 109.35},
        {"preco_min": 200.0, "preco_max": float('inf'), "custo": 118.15},
    ],
    # Faixa de peso: De 60 a 70 kg
    "De 60 a 70 kg": [
        {"preco_min": 0.0, "preco_max": 18.99, "custo": 8.15},
        {"preco_min": 19.0, "preco_max": 48.99, "custo": 11.95},
        {"preco_min": 49.0, "preco_max": 78.99, "custo": 13.15},
        {"preco_min": 79.0, "preco_max": 99.99, "custo": 80.25},
        {"preco_min": 100.0, "preco_max": 119.99, "custo": 92.95},
        {"preco_min": 120.0, "preco_max": 149.99, "custo": 105.05},
        {"preco_min": 150.0, "preco_max": 199.99, "custo": 117.15},
        {"preco_min": 200.0, "preco_max": float('inf'), "custo": 126.55},
    ],
    # Faixa de peso: De 70 a 80 kg
    "De 70 a 80 kg": [
        {"preco_min": 0.0, "preco_max": 18.99, "custo": 8.25},
        {"preco_min": 19.0, "preco_max": 48.99, "custo": 12.15},
        {"preco_min": 49.0, "preco_max": 78.99, "custo": 13.35},
        {"preco_min": 79.0, "preco_max": 99.99, "custo": 83.95},
        {"preco_min": 100.0, "preco_max": 119.99, "custo": 97.05},
        {"preco_min": 120.0, "preco_max": 149.99, "custo": 109.85},
        {"preco_min": 150.0, "preco_max": 199.99, "custo": 122.45},
        {"preco_min": 200.0, "preco_max": float('inf'), "custo": 132.25},
    ],
    # Faixa de peso: De 80 a 90 kg
    "De 80 a 90 kg": [
        {"preco_min": 0.0, "preco_max": 18.99, "custo": 8.35},
        {"preco_min": 19.0, "preco_max": 48.99, "custo": 12.35},
        {"preco_min": 49.0, "preco_max": 78.99, "custo": 13.55},
        {"preco_min": 79.0, "preco_max": 99.99, "custo": 93.25},
        {"preco_min": 100.0, "preco_max": 119.99, "custo": 107.45},
        {"preco_min": 120.0, "preco_max": 149.99, "custo": 122.05},
        {"preco_min": 150.0, "preco_max": 199.99, "custo": 136.05},
        {"preco_min": 200.0, "preco_max": float('inf'), "custo": 146.95},
    ],
    # Faixa de peso: De 90 a 100 kg
    "De 90 a 100 kg": [
        {"preco_min": 0.0, "preco_max": 18.99, "custo": 8.45},
        {"preco_min": 19.0, "preco_max": 48.99, "custo": 12.55},
        {"preco_min": 49.0, "preco_max": 78.99, "custo": 13.75},
        {"preco_min": 79.0, "preco_max": 99.99, "custo": 106.55},
        {"preco_min": 100.0, "preco_max": 119.99, "custo": 123.95},
        {"preco_min": 120.0, "preco_max": 149.99, "custo": 139.55},
        {"preco_min": 150.0, "preco_max": 199.99, "custo": 155.55},
        {"preco_min": 200.0, "preco_max": float('inf'), "custo": 167.95},
    ],
    # Faixa de peso: De 100 a 125 kg
    "De 100 a 125 kg": [
        {"preco_min": 0.0, "preco_max": 18.99, "custo": 8.55},
        {"preco_min": 19.0, "preco_max": 48.99, "custo": 12.75},
        {"preco_min": 49.0, "preco_max": 78.99, "custo": 13.95},
        {"preco_min": 79.0, "preco_max": 99.99, "custo": 119.25},
        {"preco_min": 100.0, "preco_max": 119.99, "custo": 138.05},
        {"preco_min": 120.0, "preco_max": 149.99, "custo": 156.05},
        {"preco_min": 150.0, "preco_max": 199.99, "custo": 173.95},
        {"preco_min": 200.0, "preco_max": float('inf'), "custo": 187.95},
    ],
    # Faixa de peso: De 125 a 150 kg
    "De 125 a 150 kg": [
        {"preco_min": 0.0, "preco_max": 18.99, "custo": 8.65},
        {"preco_min": 19.0, "preco_max": 48.99, "custo": 12.75},
        {"preco_min": 49.0, "preco_max": 78.99, "custo": 14.15},
        {"preco_min": 79.0, "preco_max": 99.99, "custo": 126.55},
        {"preco_min": 100.0, "preco_max": 119.99, "custo": 146.15},
        {"preco_min": 120.0, "preco_max": 149.99, "custo": 165.65},
        {"preco_min": 150.0, "preco_max": 199.99, "custo": 184.65},
        {"preco_min": 200.0, "preco_max": float('inf'), "custo": 199.45},
    ],
    # Faixa de peso: Mais de 150 kg
    "Mais de 150 kg": [
        {"preco_min": 0.0, "preco_max": 18.99, "custo": 8.75},
        {"preco_min": 19.0, "preco_max": 48.99, "custo": 12.95},
        {"preco_min": 49.0, "preco_max": 78.99, "custo": 14.35},
        {"preco_min": 79.0, "preco_max": 99.99, "custo": 166.15},
        {"preco_min": 100.0, "preco_max": 119.99, "custo": 192.45},
        {"preco_min": 120.0, "preco_max": 149.99, "custo": 217.55},
        {"preco_min": 150.0, "preco_max": 199.99, "custo": 242.55},
        {"preco_min": 200.0, "preco_max": float('inf'), "custo": 261.95},
    ],
}

# Custo por Oferecer Frete Grátis Rápido (produtos abaixo de R$ 79)
# Este é um custo OPCIONAL que o vendedor pode escolher pagar
# para oferecer frete grátis rápido em produtos abaixo de R$ 79
MERCADO_LIVRE_FRETE_GRATIS_RAPIDO_2026 = {
    "Até 0,3 kg": 12.35,
    "De 0,3 a 0,5 kg": 13.25,
    "De 0,5 a 1 kg": 13.85,
    "De 1 a 1,5 kg": 14.15,
    "De 1,5 a 2 kg": 14.45,
    "De 2 a 3 kg": 15.75,
    "De 3 a 4 kg": 17.05,
    "De 4 a 5 kg": 18.45,
    "De 5 a 6 kg": 25.45,
    "De 6 a 7 kg": 27.05,
    "De 7 a 8 kg": 28.85,
    "De 8 a 9 kg": 29.65,
    "De 9 a 11 kg": 41.25,
    "De 11 a 13 kg": 42.15,
    "De 13 a 15 kg": 45.05,
    "De 15 a 17 kg": 48.55,
    "De 17 a 20 kg": 54.75,
    "De 20 a 25 kg": 64.05,
    "De 25 a 30 kg": 65.95,
    "De 30 a 40 kg": 67.75,
    "De 40 a 50 kg": 70.25,
    "De 50 a 60 kg": 74.95,
    "De 60 a 70 kg": 80.25,
    "De 70 a 80 kg": 83.95,
    "De 80 a 90 kg": 93.25,
    "De 90 a 100 kg": 106.55,
    "De 100 a 125 kg": 119.25,
    "De 125 a 150 kg": 126.55,
    "Mais de 150 kg": 166.15,
}

# ============================================================================
# FUNÇÕES AUXILIARES
# ============================================================================

def encontrar_faixa_peso(peso_kg):
    """
    Encontra a faixa de peso correspondente para o produto
    
    Args:
        peso_kg: Peso do produto em kg
        
    Returns:
        String com a faixa de peso (ex: "Até 0,3 kg", "De 0,3 a 0,5 kg")
    """
    if peso_kg <= 0.3:
        return "Até 0,3 kg"
    elif peso_kg <= 0.5:
        return "De 0,3 a 0,5 kg"
    elif peso_kg <= 1.0:
        return "De 0,5 a 1 kg"
    elif peso_kg <= 1.5:
        return "De 1 a 1,5 kg"
    elif peso_kg <= 2.0:
        return "De 1,5 a 2 kg"
    elif peso_kg <= 3.0:
        return "De 2 a 3 kg"
    elif peso_kg <= 4.0:
        return "De 3 a 4 kg"
    elif peso_kg <= 5.0:
        return "De 4 a 5 kg"
    elif peso_kg <= 6.0:
        return "De 5 a 6 kg"
    elif peso_kg <= 7.0:
        return "De 6 a 7 kg"
    elif peso_kg <= 8.0:
        return "De 7 a 8 kg"
    elif peso_kg <= 9.0:
        return "De 8 a 9 kg"
    elif peso_kg <= 11.0:
        return "De 9 a 11 kg"
    elif peso_kg <= 13.0:
        return "De 11 a 13 kg"
    elif peso_kg <= 15.0:
        return "De 13 a 15 kg"
    elif peso_kg <= 17.0:
        return "De 15 a 17 kg"
    elif peso_kg <= 20.0:
        return "De 17 a 20 kg"
    elif peso_kg <= 25.0:
        return "De 20 a 25 kg"
    elif peso_kg <= 30.0:
        return "De 25 a 30 kg"
    elif peso_kg <= 40.0:
        return "De 30 a 40 kg"
    elif peso_kg <= 50.0:
        return "De 40 a 50 kg"
    elif peso_kg <= 60.0:
        return "De 50 a 60 kg"
    elif peso_kg <= 70.0:
        return "De 60 a 70 kg"
    elif peso_kg <= 80.0:
        return "De 70 a 80 kg"
    elif peso_kg <= 90.0:
        return "De 80 a 90 kg"
    elif peso_kg <= 100.0:
        return "De 90 a 100 kg"
    elif peso_kg <= 125.0:
        return "De 100 a 125 kg"
    elif peso_kg <= 150.0:
        return "De 125 a 150 kg"
    else:
        return "Mais de 150 kg"


def calcular_custo_operacional_ml(preco, peso_kg):
    """
    Calcula o custo operacional do Mercado Livre baseado no preço e peso
    
    Args:
        preco: Preço do produto em R$
        peso_kg: Peso do produto em kg
        
    Returns:
        Float com o custo operacional em R$
    """
    # Encontrar a faixa de peso
    faixa_peso = encontrar_faixa_peso(peso_kg)
    
    # Buscar a tabela de custos para essa faixa de peso
    if faixa_peso not in MERCADO_LIVRE_CUSTO_OPERACIONAL_2026:
        return 0.0
    
    tabela_faixas = MERCADO_LIVRE_CUSTO_OPERACIONAL_2026[faixa_peso]
    
    # Encontrar o custo para a faixa de preço
    for faixa in tabela_faixas:
        if faixa["preco_min"] <= preco <= faixa["preco_max"]:
            return faixa["custo"]
    
    return 0.0


def calcular_frete_gratis_rapido_ml(peso_kg):
    """
    Calcula o custo por oferecer frete grátis rápido (produtos abaixo de R$ 79)
    
    Args:
        peso_kg: Peso do produto em kg
        
    Returns:
        Float com o custo em R$
    """
    faixa_peso = encontrar_faixa_peso(peso_kg)
    return MERCADO_LIVRE_FRETE_GRATIS_RAPIDO_2026.get(faixa_peso, 0.0)


# ============================================================================
# REGRAS DE FRETE GRÁTIS
# ============================================================================

# Frete Grátis Padrão (oferecido pelo Mercado Livre)
# Produtos de R$ 19 a R$ 78,99
MERCADO_LIVRE_FRETE_GRATIS_PADRAO_MIN = 19.0
MERCADO_LIVRE_FRETE_GRATIS_PADRAO_MAX = 78.99

# Frete Grátis Rápido (obrigatório a partir de R$ 79)
MERCADO_LIVRE_FRETE_GRATIS_RAPIDO_MIN = 79.0

# ============================================================================
# OBSERVAÇÕES IMPORTANTES
# ============================================================================

"""
MUDANÇAS PRINCIPAIS (Março 2026):

1. TAXA FIXA FOI REMOVIDA
   - Não existe mais o conceito de "taxa fixa" de R$ 6,25 a R$ 6,75
   
2. NOVO MODELO: CUSTO OPERACIONAL
   - Aplica-se a TODOS os produtos
   - Baseado em PESO + FAIXA DE PREÇO
   - Mesmo quando o envio é pago pelo comprador
   
3. FRETE GRÁTIS
   - R$ 19 a R$ 78,99: Frete grátis PADRÃO (oferecido pelo ML, sem custo extra)
   - A partir de R$ 79: Frete grátis RÁPIDO (obrigatório)
   - Abaixo de R$ 79: Pode optar por frete grátis rápido (custo adicional opcional)

4. CÁLCULO DE CUSTOS
   - Para TODOS os produtos: Custo Operacional (baseado em peso + preço)
   - Opcional (produtos < R$ 79): Custo por Frete Grátis Rápido
   
5. VÁLIDO PARA
   - Produtos novos
   - Enviados por Envios Full, Coleta e Agências de Mercado Livre ou conveniadas
   - Todas as regiões do Brasil

Referência: https://www.mercadolivre.com.br/ajuda/prueba-nueva-tabla-seller_48392
"""
