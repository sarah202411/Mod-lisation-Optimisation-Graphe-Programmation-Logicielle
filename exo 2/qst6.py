import random
import time
from gurobipy import *

# Paramètres pour les valeurs de n (scénarios) et p (projets)
p_values = [5, 10, 15]
n_values = [10, 15, 20]

# Fonction pour générer une instance aléatoire
def generate_instance(n, p):
    # Générer des coûts aléatoires (entre 1 et 100)
    costs = [random.randint(1, 100) for _ in range(p)]
    # Générer des utilités aléatoires pour chaque projet et chaque scénario
    utilities = [[random.randint(1, 100) for _ in range(p)] for _ in range(n)]
    # Calculer le budget comme 50% de la somme des coûts
    budget = sum(costs) * 0.5
    return costs, utilities, budget

# Fonction pour résoudre le problème de sac-à-dos max owa
def sac_a_dos_max_owa(n, p, costs, utilities, budget):
    # Générer les poids pour l'OWA, avec \( n \) poids
    weights = [n - i for i in range(n)]  # Poids décroissants

    # Créer le modèle
    model = Model("MaxOWA")

    # Variables binaires pour les projets (1 si sélectionné, 0 sinon)
    x = [model.addVar(vtype=GRB.BINARY, name=f"x{j}") for j in range(p)]

    # Variables pour les scénarios
    z = model.addVars(n, vtype=GRB.CONTINUOUS, name="z")

    # Contraintes pour les valeurs de z
    for i in range(n):
        model.addConstr(z[i] == quicksum(utilities[i][j] * x[j] for j in range(p)), f"Scenario_{i}_z")

    # Contraintes de tri (généralisation de `z1 <= z2`)
    for i in range(n - 1):
        model.addConstr(z[i] <= z[i + 1], f"z_triée_{i}")  # Impose un ordre croissant

    # Contrainte de budget
    model.addConstr(quicksum(costs[j] * x[j] for j in range(p)) <= budget, "Budget")

    # Fonction objectif : Maximiser l'OWA
    model.setObjective(quicksum(weights[i] * z[i] for i in range(n)), GRB.MAXIMIZE )

    # Résolution
    model.optimize()

    return 




# Fonction pour calculer le temps moyen de résolution
def calculate_average_time(n_values, p_values, instances=10):
    results = {}
    
    for n in n_values:  # Parcourir les valeurs de n
        for p in p_values:  # Parcourir les valeurs de p
            total_time = 0
            for _ in range(instances):  # Résoudre pour plusieurs instances
                costs, utilities, budget = generate_instance(n, p)  # Générer une instance
                start_time = time.time()  # Noter le temps de début
                sac_a_dos_max_owa(n, p, costs, utilities, budget)
                total_time += time.time() - start_time  # Ajouter le temps écoulé
            results[(n, p)] = total_time / instances  # Calculer le temps moyen
    
    return results

# Calcul des temps moyens
average_times = calculate_average_time(n_values, p_values)

# Affichage des résultats
for (n, p), avg_time in average_times.items():
    print(f"Temps moyen pour {n} scénarios et {p} projets : {avg_time:.4f} s")
