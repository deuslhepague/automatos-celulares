# Modelagem Predador-Presa com Autômatos Celulares (Wa-Tor)

Implementação do modelo Wa-Tor (Dewdney, 1984) para simular a dinâmica populacional entre presas e predadores usando autômatos celulares. O trabalho foi feito para a disciplina de Autômatos Celulares (UFRPE) e compara o comportamento espacializado do modelo com as previsões clássicas de Lotka-Volterra.

## Conteúdo do repositório

- `codigo.py` — script em Python que roda a simulação e gera os gráficos
- `Artigo.pdf` — artigo completo com fundamentação teórica, metodologia e discussão dos resultados
- `grafico_serie_temporal.png` — evolução das populações ao longo do tempo
- `grafico_espaco_fase.png` — trajetória do sistema no espaço de fase (presas x predadores)

## Sobre o modelo

O ambiente é uma grade 100x100 com condições de contorno periódicas (topologia toroidal). Cada célula pode estar em um de três estados: vazia, presa ou predador. As regras de transição são aplicadas localmente, considerando a vizinhança de von Neumann (4 vizinhos ortogonais), com atualização sequencial aleatória para evitar conflitos entre agentes.

Presas se movem para células vazias e se reproduzem após um número fixo de ciclos. Predadores perdem energia a cada passo, comem presas na vizinhança quando possível (recuperando energia) e morrem de inanição se a energia chega a zero.

Os parâmetros principais estão no início do `codigo.py`:

| Parâmetro | Valor |
|---|---|
| Tamanho da grade | 100x100 |
| Passos de tempo | 800 |
| Reprodução da presa | 3 ciclos |
| Reprodução do predador | 10 ciclos |
| Energia inicial do predador | 4 |
| Ganho de energia ao comer | 2 |
| Densidade inicial de presas | 40% |
| Densidade inicial de predadores | 5% |

## Como rodar

```bash
pip install numpy matplotlib
python codigo.py
```

O script imprime o progresso da simulação no terminal e salva os dois gráficos (série temporal e espaço de fase) na pasta atual.

## Resultados

A simulação reproduz oscilações populacionais defasadas entre presas e predadores, semelhantes ao padrão previsto por Lotka-Volterra, mas com flutuações locais que o modelo contínuo não captura. Mesmo em momentos de baixa população, não houve extinção simultânea das espécies — efeito atribuído no artigo à formação de refúgios espaciais (chamados de "refúgios topológicos"), onde grupos de presas distantes dos predadores escapam temporariamente da predação.
