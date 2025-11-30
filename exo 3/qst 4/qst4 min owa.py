import random
import time
from gurobipy import *

def generate_random_graph(p, n):
    nodes = [f'n{i}' for i in range(p)]
    arcs = {}
    
    # Générer les arcs avec une densité entre 30% et 50%
    num_arcs = random.randint(int(0.3 * p * (p - 1)), int(0.5 * p * (p - 1)))
    for _ in range(num_arcs):
        u, v = random.sample(nodes, 2)  # Choisir deux nœuds distincts
        if (u, v) not in arcs:  # Assurer des arcs uniques
            costs = [random.randint(1, 10) for _ in range(n)]
            arcs[(u, v)] = costs

    return nodes, arcs

# Calcul des coûts optimaux
def calculate_ts_opt(arcs, p, n):
    ts_opt = []
    source, dest = 0, p - 1  

    for s in range(n):
        model = Model(f"graphe_scenario_{s}")

        # Variables de décision : x_ij = 1 si l'arc (i, j) est utilisé, sinon 0
        x = model.addVars(arcs.keys(), vtype=GRB.BINARY, name="x")

        # Fonction objectif : minimiser le coût total pour le scénario s
        model.setObjective(quicksum(x[arc] * arcs[arc][s] for arc in arcs), GRB.MINIMIZE)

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

        if model.status == GRB.OPTIMAL:
            ts_opt.append(model.objVal)
        else:
            ts_opt.append(float('inf'))  # Si le problème n'est pas solvable, on met un coût infini

    return ts_opt

# Résolution du problème Max OWA pour un graphe donné
def solve_min_owa(p, nodes, arcs, n, ts_opt):
    weights = [n-i for i in range(n)]  # Poids décroissant

    # Création du modèle
    model = Model("min_owa")

    # Variables
    x = model.addVars(arcs.keys(), vtype=GRB.BINARY, name="x")  # Variables pour les arcs
    ts = model.addVars(n, vtype=GRB.CONTINUOUS, name="ts")  # Coût total pour chaque scénario
    z = model.addVars(n, vtype=GRB.CONTINUOUS, name="z")  # Valeurs triées
    regrets = model.addVars(n, vtype=GRB.CONTINUOUS, name="regrets")  # Regrets

    # Fonction objectif : maximiser OWA pondérée
    model.setObjective(quicksum(weights[i] * z[i] for i in range(n)), GRB.MINIMIZE)

    # Contraintes de connectivité
    source, dest = 1, p-1
    for sommet in nodes:
        if sommet not in [source, dest]:
            model.addConstr(
                sum(x[arc] for arc in arcs if arc[1] == sommet) ==
                sum(x[arc] for arc in arcs if arc[0] == sommet),
                name=f"connectivite_{sommet}"
            )

    # Calcul des coûts des chemins pour chaque scénario
    for s in range(n):
        model.addConstr(
            ts[s] == quicksum(arcs[arc][s] * x[arc] for arc in arcs),
            name=f"cout_total_scenario_{s}"
        )
    
    # Calcul des regrets
    for s in range(n):
        model.addConstr(regrets[s] == ts[s] - ts_opt[s], name=f"regret_scenario_{s}")

    # Contrainte z ≥ regrets_s
    for s in range(n):
        model.addConstr(z[s] >= regrets[s], name=f"constrainte_z_vs_regrets_{s}")

    # Tri des regrets :  (ordre décroissant)   
    for s in range(n-1):
        model.addConstr(z[s] >= z[s + 1], name=f"ordre_décroissant_{s}")

    # Résolution
    start_time = time.time()
    model.optimize()
    end_time = time.time()

    return end_time - start_time  # Retourner le temps de résolution

# Paramètres
n_values = [2, 5, 10]  # Nombre de scénarios
p_values = [10, 15, 20]  # Nombre de nœuds

# Stockage des résultats
results = {}

# Simulation
for n in n_values:
    for p in p_values:
        times = []
        
        for _ in range(10):  # 10 instances aléatoires
            # Génération d'un graphe aléatoire
            nodes, arcs = generate_random_graph(p, n)
            ts_opt = calculate_ts_opt(arcs, p, n)  # Calculer les ts_opt pour chaque scénario
            time_taken = solve_min_owa(p, nodes, arcs, n, ts_opt)  # Résoudre le problème de regret maximal
            times.append(time_taken)
        
        results[(n, p)] = sum(times) / len(times)  # Temps moyen

# Affichage des résultats
print("\nTemps moyen de résolution (en secondes) :")
for (n, p), avg_time in results.items():
    print(f"n={n}, p={p} : {avg_time:.4f} secondes")
