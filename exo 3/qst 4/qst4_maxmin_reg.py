import random
import time
from gurobipy import *

def generate_random_graph(p, n):
    """
    Génère un graphe aléatoire avec p noeuds et n scénarios.
    Les coûts des arcs sont tirés aléatoirement dans l'intervalle [1, 100].
    """
    arcs = {}
    for i in range(p):
        for j in range(i + 1, p):
            # Ajouter un arc avec une probabilité de 30-50%
            if random.random() < 0.4:
                arc_costs = tuple(random.randint(1, 100) for _ in range(n))
                arcs[(i, j)] = arc_costs
    return arcs




def calculate_ts_opt(arcs, p, n):

    ts_opt = []
    source, dest = 0, p - 1  

    for s in range(n):
        model = Model(f"graphe_scenario_{s}")

        # Variables de décision : x_ij = 1 si l'arc (i, j) est utilisé, sinon 0
        x = model.addVars(arcs.keys(), vtype=GRB.BINARY, name="x")

        # Fonction objectif : minimiser le coût total pour le scénario s
        model.setObjective(sum(x[arc] * cost for arc, cost in arcs.items()), GRB.MINIMIZE)

        # Contraintes de flux
        for node in range(p):
            if node == source:  # Flux sortant de la source
                model.addConstr(sum(x[i, j] for i, j in arcs if i == node) == 1)
            elif node == dest:  # Flux entrant dans la destination
                model.addConstr(sum(x[i, j] for i, j in arcs if j == node) == 1)
            else:  # Flux équilibré pour les autres nœuds
                model.addConstr(sum(x[i, j] for i, j in arcs if i == node) ==
                                sum(x[i, j] for i, j in arcs if j == node))

        # Résolution du modèle
        model.optimize()

        # Ajouter la valeur optimale pour ce scénario
        ts_opt.append(model.objVal)

    return ts_opt







def solve_minmax_regret(arcs, p, n, ts_opt):

    model = Model("Minmax regret")
    
    # Variables de décision
    x = model.addVars(arcs.keys(), vtype=GRB.BINARY, name="x")
    R = model.addVar(vtype=GRB.CONTINUOUS, name="R")  # Regret maximal
    
    # Fonction objectif : minimiser le regret maximal
    model.setObjective(R, GRB.MINIMIZE)
    
    # Contraintes de regret pour chaque scénario
    for s in range(n):
        model.addConstr(
            R >= quicksum(arcs[i, j][s] * x[i, j] for i, j in arcs.keys()) - ts_opt[s], f"regret_s{s}" )
    
    # Contraintes de connectivité
    model.addConstr(
        quicksum(x[0, j] for j in range(1, p) if (0, j) in arcs) == 1, "source"      # la source 1 
    )
    model.addConstr(
        quicksum(x[i, p-1] for i in range(p-1) if (i, p-1) in arcs) == 1, "destination"  # DESTINATION p-1
    )
    for node in range(1, p-1):
        model.addConstr(
            quicksum(x[i, node] for i in range(p) if (i, node) in arcs) == quicksum(x[node, j] for j in range(p) if (node, j) in arcs),  f"flow_{node}")
    
    # Résolution
    start_time = time.time()
    model.optimize()
    end_time = time.time()

    return end_time - start_time  # Retourne le temps de résolution

# Paramètres
n_values = [2, 5, 10]  # Nombre de scénarios
p_values = [10, 15,20]  # Nombre de nœuds

# Stockage des résultats
results = {}

# Simulation
for n in n_values:
    for p in p_values:
        times = []
        ts_opt = [random.randint(50, 200) for _ in range(n)]  # Valeurs optimales pour chaque scénario
        for _ in range(10):  # 10 instances aléatoires
            arcs = generate_random_graph(p, n)
            time_taken = solve_minmax_regret(arcs, p, n, ts_opt)
            times.append(time_taken)
        results[(n, p)] = sum(times) / len(times)  # Temps moyen

# Affichage des résultats
print("\nTemps moyen de résolution (en secondes) :")
for (n, p), avg_time in results.items():
    print(f"n={n}, p={p} : {avg_time:.4f} secondes")
