from gurobipy import *
import random
import time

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

# Résolution du problème Max OWA pour un graphe donné
def solve_max_owa(nodes, arcs, n):
    weights = [n - i for i in range(n)]       # pour avoir poids décroissant


    # Création du modèle
    model = Model("max_owa")

    # Variables
    x = model.addVars(arcs, vtype=GRB.BINARY, name="x")  # Variables pour les arcs
    ts = model.addVars(n, vtype=GRB.CONTINUOUS, name="ts")  # Coût total pour chaque scénario
    z = model.addVars(n, vtype=GRB.CONTINUOUS, name="z")  # Valeurs triées

    # Fonction objectif : maximiser OWA pondérée
    model.setObjective(quicksum(weights[i] * z[i] for i in range(n)), GRB.MAXIMIZE)

    # Contraintes de connectivité
    source, dest = 1, p-1
    for sommet in sommets:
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

    # Contraintes sur les valeurs triées
    for s in range(n):
        model.addConstr(z[s] <= ts[s], name=f"tri_{s}")
    for s in range(n-1):
        model.addConstr(z[s] <= z[s + 1], name=f"ordre_croissant_{s}")

    # Résolution
    model.optimize()

    # Collecte des résultats
    if model.status == GRB.OPTIMAL:
        selected_arcs = [arc for arc in arcs if x[arc].x > 0.5]
        return model.objVal, selected_arcs
    else:
        return None, []

# Simulation
n_values = [2, 5, 10]  # Nombre de scénarios
p_values = [10, 15,20]  # Nombre de noeuds
num_instances = 10  # Nombre d'instances par combinaison

results = {}

for n in n_values:
    for p in p_values:
        resolution_times = []
        for _ in range(num_instances):
            # Génération d'un graphe aléatoire
            sommets, arcs = generate_random_graph(p, n)
        
            start_time = time.time()
            obj_value, selected_arcs = solve_max_owa(sommets, arcs, n)
            end_time = time.time()
            resolution_times.append(end_time - start_time)

        # Calcul du temps moyen
        avg_time = sum(resolution_times) / len(resolution_times)
        results[(n, p)] = avg_time

# Affichage des résultats
print("\nTemps moyen de résolution (en secondes) :")
for (n, p), avg_time in results.items():
    print(f"Scénarios : {n}, Nœuds : {p} => Temps moyen : {avg_time:.4f} sec")
