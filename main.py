import random
import heapq

GRID_SIZE = 10

class Ambiente:
    def __init__(self, tamanho=10, obstaculos=None, custos=False):
        self.tamanho = tamanho
        self.obstaculos = obstaculos if obstaculos else []
        self.custos = {}

        if custos:
            for i in range(tamanho):
                for j in range(tamanho):
                    self.custos[(i, j)] = random.randint(1, 5)

    def vizinhos(self, pos):
        x, y = pos
        moves = []

        direcoes = [(x-1,y),(x+1,y),(x,y-1),(x,y+1)]

        for nx, ny in direcoes:
            if 0 <= nx < self.tamanho and 0 <= ny < self.tamanho:
                if (nx, ny) not in self.obstaculos:
                    moves.append((nx, ny))
        return moves

def agente_reativo():
    pos = (random.randint(0,9), random.randint(0,9))
    print("Inicial:", pos)

    for _ in range(20):
        x, y = pos
        moves = []

        if x > 0: moves.append((x-1,y))
        if x < 9: moves.append((x+1,y))
        if y > 0: moves.append((x,y-1))
        if y < 9: moves.append((x,y+1))

        pos = random.choice(moves)
        print(pos)

def agente_modelo():
    env = Ambiente(10)
    pos = (0,0)
    visitados = set()

    for _ in range(50):
        visitados.add(pos)
        viz = env.vizinhos(pos)

        nao_visitados = [v for v in viz if v not in visitados]

        if nao_visitados:
            pos = random.choice(nao_visitados)
        else:
            pos = random.choice(viz)

        print(pos)

def bfs(inicio, objetivo, env):
    fila = [(inicio, [inicio])]
    visitados = set()

    while fila:
        atual, caminho = fila.pop(0)

        if atual == objetivo:
            return caminho

        visitados.add(atual)

        for viz in env.vizinhos(atual):
            if viz not in visitados:
                fila.append((viz, caminho + [viz]))

    return None

def dijkstra(inicio, objetivo, env):
    fila = [(0, inicio, [inicio])]
    visitados = set()

    while fila:
        custo, atual, caminho = heapq.heappop(fila)

        if atual == objetivo:
            return caminho, custo

        if atual in visitados:
            continue

        visitados.add(atual)

        for viz in env.vizinhos(atual):
            novo_custo = custo + env.custos.get(viz, 1)
            heapq.heappush(fila, (novo_custo, viz, caminho + [viz]))

    return None, None

if __name__ == "__main__":
    print("\n--- Agente Reativo ---")
    agente_reativo()

    print("\n--- Agente Modelo ---")
    agente_modelo()

    print("\n--- Agente Objetivo ---")
    env = Ambiente(10)
    caminho = bfs((0,0), (9,9), env)
    print(caminho)

    print("\n--- Agente Utilidade ---")
    env = Ambiente(10, custos=True)
    caminho, custo = dijkstra((0,0), (9,9), env)
    print(caminho, "Custo:", custo)


"""
# Projeto de Agentes Inteligentes

## Descrição
Simulação de agentes em um grid 10x10.

## Etapas

### 1. Reativo Simples
- Sem memória
- Movimentos aleatórios

### 2. Baseado em Modelo
- Memória de estados visitados
- Evita repetição

### 3. Baseado em Objetivo
- Usa BFS
- Encontra caminho válido

### 4. Baseado em Utilidade
- Usa Dijkstra
- Minimiza custo

## PEAS

### Reativo
- P: alcançar bordas
- E: grid vazio
- A: movimentos
- S: posição

### Modelo
- P: explorar máximo
- E: grid
- A: movimentos
- S: posição + memória

### Objetivo
- P: chegar destino
- E: grid
- A: movimentos
- S: posição + objetivo

### Utilidade
- P: menor custo
- E: grid com custo
- A: movimentos
- S: custos

## Execução
python arquivo.py
"""
