from modules.Read import parse_all_flowshop_instances_from_text
from modules.AG import genetic_algorithm
from modules.View import gantt_matplotlib
from modules.View import matriz_para_gantt_permutacao_zero

import time

path = r"C:\Users\lucas\Documentos\FACULDADE\COMPLEXIDADE DE ALGORITIMOS\Algoritmo_Genetico-master\data\instances.txt"

instancias = [
    "car1", "car2", "car3", "car4", "car5", "car6", "car7", "car8",
    "hel1", "hel2", "reC01", "reC03", "reC05", "reC07", "reC09", "reC11",
    "reC13", "reC15", "reC17", "reC19", "reC21", "reC23", "reC25",
    "reC27", "reC29", "reC31", "reC33", "reC35", "reC37", "reC39", "reC41"
]

print("Lendo arquivo de instâncias...")
with open(path, "r") as f:
    text = f.read()

print("Processando instâncias...")
flowshop_instances = parse_all_flowshop_instances_from_text(text)

# Loop nas instâncias desejadas
for name in instancias:
    inst = flowshop_instances[name]
    print("=" * 60)
    print(f"Instância: {name}")
    #print(f"Descrição: {inst['description']}")
    print(f"Tarefas: {inst['n_jobs']}, Máquinas: {inst['n_machines']}")

    # roda o algoritmo genético
    start = time.time()
    best_order, makespan, tempos_termino, tempos = genetic_algorithm(inst)
    end = time.time()

    print(f"Melhor sequência encontrada: {best_order}")
    data = matriz_para_gantt_permutacao_zero(tempos_termino, tempos, best_order)
    gantt_matplotlib(data)
    print(f"Makespan: {makespan}")
    print(f"Tempo de execução: {end - start:.2f} s")
