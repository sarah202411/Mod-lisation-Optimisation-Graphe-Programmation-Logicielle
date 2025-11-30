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

def maxmin(arcs, p, n):
    model = Model("Maxmin")

    # Déclaration des variables binaires pour chaque arc
    x = {}
    for (i, j) in arcs:
        x[(i, j)] = model.addVar(vtype=GRB.BINARY, name=f"x_{i}_{j}")

    # Variable pour la valeur de g (maximin)
    g = model.addVar(vtype=GRB.CONTINUOUS, name="g")

    # Mise à jour du modèle
    model.update()

    # Fonction objectif : Maximiser g (maximin)
    model.setObjective(g, GRB.MAXIMIZE)

    # Contraintes de conservation de flux
    for sommet in range(p):
        if sommet != 0 and sommet != p-1:  # Pas la source ni la destination
            model.addConstr(
                quicksum(x.get((i, sommet), 0) for i in range(p) if (i, sommet) in arcs) == 
                quicksum(x.get((sommet, j), 0) for j in range(p) if (sommet, j) in arcs),
                name=f"Conservation_{sommet}" )

    # Départ depuis la source et arrivée à la destination
    model.addConstr(quicksum(x[(0, j)] for j in range(1, p) if (0, j) in arcs) == 1, "Depart_source")
    model.addConstr(quicksum(x[(i, p-1)] for i in range(p-1) if (i, p-1) in arcs) == 1, "Arrivee_destination")

    # Contraintes de maximin pour chaque scénario
    for s in range(n):
        model.addConstr(g <= quicksum(arcs[(i, j)][s] * x[(i, j)] for (i, j) in arcs), f"Maxmin_scenario_{s}")

    # Résolution du modèle
    start_time = time.time()
    model.optimize()
    end_time = time.time()

    return end_time - start_time  # Retourner le temps de résolution

# Paramètres
n_values = [2, 5, 10]  # Nombre de scénarios
p_values = [10, 15, 20]  # Nombre de nœuds

# Stockage des résultats
results = {}

# Génération et résolution des instances
for n in n_values:
    for p in p_values:
        times = []
        for _ in range(10):  # 10 instances aléatoires
            nodes, arcs = generate_random_graph(p, n)
            time_taken = maxmin(arcs, p, n)
            times.append(time_taken)
        results[(n, p)] = sum(times) / len(times)  # Temps moyen

# Affichage des résultats
print("\nTemps moyen de résolution (en secondes) :")
for (n, p), avg_time in results.items():
    print(f"Temps moyen de résolution pour n={n}, p={p}: {avg_time:.4f} secondes")
