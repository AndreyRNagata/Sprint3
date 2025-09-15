# ----------------------------------------------------
# CHALLENGE 2025 - Dynamic Programming (Sprint 3)
# Grupo:
#   Andrey Nagata – RM555339
#   Henrique Soubhia – RM554493
#   Oliver Kanai – RM554954
#   Pedro Gutierre – RM555445
#   William Weile – RM555132

# ----------------------------------------------------

# Lista de insumos: (nome, quantidade consumida, validade em dias)
consumos = [
    ("Reagente A", 5, 30),
    ("Reagente B", 2, 15),
    ("Reagente C", 10, 20),
    ("Reagente D", 7, 25),
    ("Reagente E", 3, 10),
]

# ====================================================
# 1) FILA (Queue)
# ====================================================
# Estrutura: Primeiro que entra, primeiro que sai (FIFO).
# Uso no contexto: registrar o consumo diário em ordem cronológica.
# ====================================================
from collections import deque

fila_consumo = deque(consumos)  # insere todos na fila

print("=== FILA (ordem cronológica) ===")
for item in fila_consumo:
    print(f"Insumo: {item[0]} | Quantidade: {item[1]} | Validade: {item[2]} dias")


# ====================================================
# 2) PILHA (Stack)
# ====================================================
# Estrutura: Último que entra, primeiro que sai (LIFO).
# Uso no contexto: consultar consumos recentes (histórico inverso).
# ====================================================
pilha_consumo = list(consumos)  # transforma lista em pilha

print("\n=== PILHA (ordem inversa) ===")
while pilha_consumo:
    item = pilha_consumo.pop()  # remove sempre o último
    print(f"Insumo: {item[0]} | Quantidade: {item[1]} | Validade: {item[2]} dias")


# ====================================================
# 3) BUSCA SEQUENCIAL
# ====================================================
# Percorre a lista inteira até encontrar o insumo.
# Vantagem: funciona mesmo sem lista ordenada.
# ====================================================
def busca_sequencial(lista, nome):
    for item in lista:
        if item[0] == nome:
            return item
    return None

resultado_seq = busca_sequencial(consumos, "Reagente C")
print("\n=== BUSCA SEQUENCIAL ===")
print("Resultado:", resultado_seq)


# ====================================================
# 4) BUSCA BINÁRIA
# ====================================================
# Divide a lista em metades sucessivas (O(log n)).
# Exige lista previamente ORDENADA.
# ====================================================
def busca_binaria(lista, nome):
    esquerda, direita = 0, len(lista) - 1
    while esquerda <= direita:
        meio = (esquerda + direita) // 2
        if lista[meio][0] == nome:
            return lista[meio]
        elif lista[meio][0] < nome:
            esquerda = meio + 1
        else:
            direita = meio - 1
    return None

consumos_ordenados_nome = sorted(consumos, key=lambda x: x[0])
resultado_bin = busca_binaria(consumos_ordenados_nome, "Reagente C")

print("\n=== BUSCA BINÁRIA ===")
print("Lista ordenada por nome:", consumos_ordenados_nome)
print("Resultado:", resultado_bin)


# ====================================================
# 5) MERGE SORT
# ====================================================
# Algoritmo estável e eficiente (O(n log n)).
# Aqui: ordenar por quantidade consumida.
# ====================================================
def merge_sort(lista):
    if len(lista) <= 1:
        return lista
    meio = len(lista) // 2
    esquerda = merge_sort(lista[:meio])
    direita = merge_sort(lista[meio:])
    return merge(esquerda, direita)

def merge(esq, dir):
    resultado = []
    while esq and dir:
        if esq[0][1] < dir[0][1]:  # compara pela QUANTIDADE
            resultado.append(esq.pop(0))
        else:
            resultado.append(dir.pop(0))
    resultado.extend(esq if esq else dir)
    return resultado

ordenado_quantidade = merge_sort(consumos.copy())
print("\n=== MERGE SORT (por quantidade consumida) ===")
for item in ordenado_quantidade:
    print(f"Insumo: {item[0]} | Quantidade: {item[1]} | Validade: {item[2]} dias")


# ====================================================
# 6) QUICK SORT
# ====================================================
# Algoritmo rápido na média (O(n log n)), mas instável.
# Aqui: ordenar por validade (dias restantes).
# ====================================================
def quick_sort(lista):
    if len(lista) <= 1:
        return lista
    pivo = lista[0]
    menores = [x for x in lista[1:] if x[2] <= pivo[2]]  # compara VALIDADE
    maiores = [x for x in lista[1:] if x[2] > pivo[2]]
    return quick_sort(menores) + [pivo] + quick_sort(maiores)

ordenado_validade = quick_sort(consumos.copy())
print("\n=== QUICK SORT (por validade) ===")
for item in ordenado_validade:
    print(f"Insumo: {item[0]} | Quantidade: {item[1]} | Validade: {item[2]} dias")
