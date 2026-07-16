import numpy as np
import matplotlib.pyplot as plt
import random

# 1. PARÂMETROS GERAIS DA GRADE E TEMPO
TAMANHO_GRADE = 100      # Matriz L ampliada para 100x100 (aumenta o refúgio espacial)
PASSOS_TEMPO = 800       # Duração da simulação em iterações discretas

# 2. PARÂMETROS DO MODELO
REPRODUCAO_PRESA = 3     # Ciclos necessários para reprodução da presa (Estado 1)
REPRODUCAO_PRED = 10     # Ciclos necessários para reprodução do predador (Estado 2)
ENERGIA_INICIAL = 4      # Energia natural e inicial do predador
GANHO_ENERGIA = 2        # Incremento de energia ao consumir uma presa

# 3. DENSIDADES DE CONDIÇÃO INICIAL
DENSIDADE_PRESA = 0.40   # 40% da grade inicializada no Estado 1
DENSIDADE_PRED = 0.05    # 5% da grade inicializada no Estado 2

# 4. DEFINIÇÃO DO DOMÍNIO DE ESTADOS (S)
VAZIO = 0
PRESA = 1
PREDADOR = 2

# Estruturas de dados (Tensores) para o estado celular local
matriz_estado = np.zeros((TAMANHO_GRADE, TAMANHO_GRADE), dtype=int)
matriz_idade = np.zeros((TAMANHO_GRADE, TAMANHO_GRADE), dtype=int)
matriz_energia = np.zeros((TAMANHO_GRADE, TAMANHO_GRADE), dtype=int)

# Inicialização Estocástica da Grade
for x in range(TAMANHO_GRADE):
    for y in range(TAMANHO_GRADE):
        probabilidade = random.random()
        if probabilidade < DENSIDADE_PRED:
            matriz_estado[x, y] = PREDADOR
            matriz_energia[x, y] = ENERGIA_INICIAL
            matriz_idade[x, y] = random.randint(0, REPRODUCAO_PRED)
        elif probabilidade < DENSIDADE_PRED + DENSIDADE_PRESA:
            matriz_estado[x, y] = PRESA
            matriz_idade[x, y] = random.randint(0, REPRODUCAO_PRESA)

# Vizinhança de von Neumann com fronteiras periódicas
def buscar_vizinhanca(x, y):
    norte = ((x - 1) % TAMANHO_GRADE, y)
    sul   = ((x + 1) % TAMANHO_GRADE, y)
    oeste = (x, (y - 1) % TAMANHO_GRADE)
    leste = (x, (y + 1) % TAMANHO_GRADE)
    return [norte, sul, oeste, leste]

# Função de Transição de Estados (phi)
def atualizar_estado_celular():
    # Estratégia de atualização sequencial aleatória para evitar colisões espaciais
    indices = [(i, j) for i in range(TAMANHO_GRADE) for j in range(TAMANHO_GRADE)]
    random.shuffle(indices)
    
    celulas_processadas = np.zeros((TAMANHO_GRADE, TAMANHO_GRADE), dtype=bool)

    for x, y in indices:
        estado_atual = matriz_estado[x, y]
        
        # Ignora células vazias ou já processadas no tempo t
        if estado_atual == VAZIO or celulas_processadas[x, y]:
            continue
            
        vizinhanca = buscar_vizinhanca(x, y)
        matriz_idade[x, y] += 1
        
        # Regras de Transição: Estado 1 (Presa)
        if estado_atual == PRESA:
            espacos_vazios = [v for v in vizinhanca if matriz_estado[v[0], v[1]] == VAZIO]
            
            if espacos_vazios:
                # Função Movimento
                nx, ny = random.choice(espacos_vazios)
                matriz_estado[nx, ny] = PRESA
                matriz_idade[nx, ny] = matriz_idade[x, y]
                celulas_processadas[nx, ny] = True
                
                # Função Reprodução
                if matriz_idade[nx, ny] >= REPRODUCAO_PRESA:
                    matriz_estado[x, y] = PRESA
                    matriz_idade[x, y] = 0
                    matriz_idade[nx, ny] = 0
                else:
                    matriz_estado[x, y] = VAZIO
                    matriz_idade[x, y] = 0
                    
        # Regras de Transição: Estado 2 (Predador)
        elif estado_atual == PREDADOR:
            matriz_energia[x, y] -= 1
            
            # Condição Lógica de Mortalidade
            if matriz_energia[x, y] <= 0:
                matriz_estado[x, y] = VAZIO
                matriz_idade[x, y] = 0
                matriz_energia[x, y] = 0
                continue

            presas_disponiveis = [v for v in vizinhanca if matriz_estado[v[0], v[1]] == PRESA]
            espacos_vazios = [v for v in vizinhanca if matriz_estado[v[0], v[1]] == VAZIO]
            
            nx, ny = -1, -1
            
            if presas_disponiveis:
                nx, ny = random.choice(presas_disponiveis)
                matriz_energia[x, y] += GANHO_ENERGIA
            elif espacos_vazios:
                nx, ny = random.choice(espacos_vazios)
                
            # Registro de Movimento e Reprodução
            if nx != -1:
                matriz_estado[nx, ny] = PREDADOR
                matriz_idade[nx, ny] = matriz_idade[x, y]
                matriz_energia[nx, ny] = matriz_energia[x, y]
                celulas_processadas[nx, ny] = True
                
                if matriz_idade[nx, ny] >= REPRODUCAO_PRED:
                    matriz_estado[x, y] = PREDADOR
                    matriz_idade[x, y] = 0
                    matriz_energia[x, y] = ENERGIA_INICIAL
                    matriz_idade[nx, ny] = 0
                else:
                    matriz_estado[x, y] = VAZIO
                    matriz_idade[x, y] = 0
                    matriz_energia[x, y] = 0

# ====================================================================
# FLUXO DE EXECUÇÃO E ARMAZENAMENTO DE DADOS
# ====================================================================
print("Iniciando processamento matricial (Modelo Wa-Tor)...")
dados_presas = []
dados_predadores = []

for t in range(PASSOS_TEMPO):
    contagem_presas = np.sum(matriz_estado == PRESA)
    contagem_predadores = np.sum(matriz_estado == PREDADOR)
    
    dados_presas.append(contagem_presas)
    dados_predadores.append(contagem_predadores)
    
    atualizar_estado_celular()
    
    if t % 100 == 0:
        print(f"Passo T={t}: Presas={contagem_presas}, Predadores={contagem_predadores}")

print("Simulação concluída. Gerando saídas gráficas em diretório local...")

# ====================================================================
# GERAÇÃO DE ANÁLISE GRÁFICA
# ====================================================================

# Configuração global de estilo
plt.rcParams['font.family'] = 'serif'
plt.rcParams['axes.linewidth'] = 1.2

# Figura 1
fig1, ax1 = plt.subplots(figsize=(10, 5))
ax1.plot(dados_presas, label="Presas (Estado 1)", color="#1f77b4", linewidth=1.5)
ax1.plot(dados_predadores, label="Predadores (Estado 2)", color="#d62728", linewidth=1.5)
ax1.set_title("Série Temporal da Dinâmica Populacional", fontsize=14, fontweight='bold', pad=15)
ax1.set_xlabel("Tempo (Iterações)", fontsize=12)
ax1.set_ylabel("Contagem de Células no Reticulado", fontsize=12)
ax1.legend(frameon=False, fontsize=11)
ax1.grid(True, linestyle=':', alpha=0.6)
ax1.spines['top'].set_visible(False)
ax1.spines['right'].set_visible(False)
plt.tight_layout()
plt.savefig("grafico_serie_temporal.png", dpi=300, bbox_inches='tight')

# Figura 2
fig2, ax2 = plt.subplots(figsize=(6, 6))
ax2.plot(dados_presas, dados_predadores, color="#2ca02c", alpha=0.7, linewidth=1.2)
ax2.set_title("Espaço de Fase", fontsize=14, fontweight='bold', pad=15)
ax2.set_xlabel("Contagem de Presas", fontsize=12)
ax2.set_ylabel("Contagem de Predadores", fontsize=12)
ax2.grid(True, linestyle=':', alpha=0.6)
ax2.spines['top'].set_visible(False)
ax2.spines['right'].set_visible(False)
plt.tight_layout()
plt.savefig("grafico_espaco_fase.png", dpi=300, bbox_inches='tight')

print("Imagens salvas: 'grafico_serie_temporal.png' e 'grafico_espaco_fase.png'.")
