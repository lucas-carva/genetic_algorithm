import numpy as np
import random

POPULATION_SIZE = 100
MUTATION_RATE = 0.05
CROSSOVER_RATE = 0.7
GENERATIONS = 200
TOURNAMENT_SIZE = 3


def get_processing_matrix(inst):
    times = np.array(inst["processing_times"])
    return times.T


def calcular_makespan(tempos, perm, res):
    n_m, n_j = tempos.shape
    res[0, 0] = tempos[0, perm[0]]

    for j in range(1, n_j):
        res[0, j] = tempos[0, perm[j]] + res[0, j-1]

    for m in range(1, n_m):
        res[m, 0] = tempos[m, perm[0]] + res[m-1, 0]

        for j in range(1, n_j):
            res[m, j] = tempos[m, perm[j]] + max(res[m-1, j], res[m, j-1])

    return res[-1, -1]


def random_genome(n_jobs):
    g = list(range(n_jobs))
    random.shuffle(g)
    return g

def init_population(pop_size, n_jobs):
    return [random_genome(n_jobs) for _ in range(pop_size)]

def fitness(genome, tempos):
    res = np.zeros_like(tempos)
    mk = calcular_makespan(tempos, genome, res)
    return -mk


def select_parent(pop, fits, k=TOURNAMENT_SIZE):
    best_fit = -float("inf")
    best_parent = None

    for _ in range(k):
        i = random.randrange(len(pop))
        p = pop[i]
        f = fits[i]

        if f > best_fit:
            best_fit = f
            best_parent = p
    
    return best_parent

def crossover(p1, p2):
    if random.random() < CROSSOVER_RATE:
        a, b = random.sample(range(len(p1)), 2)
        c1 = p1.copy()
        c2 = p2.copy()
        c1[a], c1[b] = c1[b], c1[a]
        c2[a], c2[b] = c2[b], c2[a]
        return c1, c2
    return p1, p2


def mutate(g):
    if random.random() < MUTATION_RATE:
        i, j = random.sample(range(len(g)), 2)
        g[i], g[j] = g[j], g[i]
    return g


def genetic_algorithm(inst):
    tempos = get_processing_matrix(inst)
    n_jobs = inst["n_jobs"]

    pop = init_population(POPULATION_SIZE, n_jobs)

    for _ in range(GENERATIONS):
        fits = [fitness(g, tempos) for g in pop]
        new_pop = []

        for _ in range(POPULATION_SIZE // 2):
            p1 = select_parent(pop, fits)
            p2 = select_parent(pop, fits)
            o1, o2 = crossover(p1, p2)
            new_pop.append(mutate(o1))
            new_pop.append(mutate(o2))

        pop = new_pop

    fits = [fitness(g, tempos) for g in pop]
    best_i = fits.index(max(fits))
    best_order = pop[best_i]
    #tempos_termino = tempos[:, best_order]

    res = np.zeros_like(tempos)
    makespan = calcular_makespan(tempos, best_order, res)

    return best_order, makespan, res, tempos
