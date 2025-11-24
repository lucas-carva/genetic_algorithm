import matplotlib.pyplot as plt
from matplotlib.colors import CSS4_COLORS, to_rgb
import pandas as pd
import numpy as np


def cor_contraste(cor):
    r, g, b = to_rgb(cor)
    luminancia = 0.299*r + 0.587*g + 0.114*b
    return "black" if luminancia > 0.5 else "white"

def gerar_100_cores():
    """Gera uma lista de 100 cores nomeadas distintas do CSS4."""
    cores = list(CSS4_COLORS.keys())
    return cores[:100]  # pega as 100 primeiras

def gantt_matplotlib(dados, grid=True):
    df = pd.DataFrame(dados)
    cores_base = gerar_100_cores()  # 100 cores nomeadas
    n = len(df)
    altura_retangulo = 0.6
    fontsize_numero = 9
    altura_figura = max(2, n * (altura_retangulo + 0.1))
    fig, ax = plt.subplots(figsize=(10, altura_figura))

    for i, row in df.iterrows():
        y_pos = n - 1 - i
        numeros = row.get("numeros", list(range(1, len(row["atividades"]) + 1)))

        for (start, dur), num in zip(row["atividades"], numeros):
            cor_caixa = cores_base[(num - 1) % len(cores_base)]  # ciclicamente
            cor_numero = cor_contraste(cor_caixa)

            ax.broken_barh(
                [(start, dur)],
                (y_pos - altura_retangulo/2, altura_retangulo),
                facecolors=cor_caixa,
                edgecolors="black",
                linewidth=1.2
            )

            ax.text(
                start + dur/2,
                y_pos,
                str(num),
                va="center",
                ha="center",
                color=cor_numero,
                fontsize=fontsize_numero,
                weight="bold"
            )

    ax.set_yticks(range(n))
    ax.set_yticklabels(df["estagio"][::-1])
    ax.set_ylim(-0.5, n - 0.5)
    ax.set_xlabel("Tempo")
    ax.set_ylabel("Máquinas")
    ax.set_title("Diagrama de Gantt - Makespan")

    if grid:
        ax.grid(True, axis="x", linestyle="--", alpha=0.7)

    plt.tight_layout()
    plt.show()

def matriz_para_gantt_permutacao_zero(tempos_termino, duracoes, numeros):

    """ 
    Converte matriz de tempos de término e duração para gantt_matplotlib
    considerando que a sequência de permutação inclui a tarefa 0.
    tempos_termino: numpy array [n_maquinas x n_tarefas] (termino da permutação)
    duracoes: numpy array [n_maquinas x n_tarefas] (duração original das tarefas)
    numeros: array 1D da permutação [tarefa0, tarefa1, ..., tarefa_n]
    """

    n_maquinas, n_tarefas = tempos_termino.shape

    dados_gantt = []



    for i in range(n_maquinas):

        atividades = []

        for j in range(n_tarefas):
            tarefa_real = numeros[j]  # agora já está correto (0-based)
            duracao = duracoes[i, tarefa_real]
            termino = tempos_termino[i, j]
            inicio = termino - duracao
            atividades.append((inicio, duracao))


        dados_gantt.append({
            "estagio": f"Máquina {i}",
            "atividades": atividades,
            "numeros": list(numeros)  # rótulos da permutaçã
        })



    return dados_gantt



# Exemplo com números diferentes por linha
dados = [
    {"estagio": "Máquina-01", "atividades": [(0, 3), (3, 2), (5, 1)], "numeros": [1, 2, 3]},
    {"estagio": "Máquina-02", "atividades":[(3, 5), (10, 4), (15, 2)], "numeros": [2, 1, 3, 4]},
    {"estagio": "Máquina-03", "atividades": [(15, 3), (19, 2), (23, 2), (26, 1)], "numeros": [1,  2, 9, 10]},
    {"estagio": "Máquina-04", "atividades": [(21, 3)], "numeros": [105]}
]

#gantt_matplotlib(dados)