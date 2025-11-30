import random
import time
from gurobipy import *

# Paramètres pour les valeurs de n (scénarios) et p (projets)
n_values = [5, 10, 15]
p_values = [10, 15, 20]

# Fonction simple pour générer une instance aléatoire
def generate_instance(n,p):
    # Générer des coûts aléatoires (entre 1 et 100)
    costs=[random.randint(1, 100) for i in range(p)]
    # Générer des utilités aléatoires pour chaque projet et chaque scénario
    utilities=[[random.randint(1, 100) for i in range(p)] for i in range(n)]
    # Calculer le budget comme 50% de la somme des coûts
    budget=sum(costs) * 0.5
    return costs, utilities, budget

# Fonction simple pour résoudre le problème de sac-à-dos robuste
def sac_a_dos(n, p, costs, utilities, budget):
    model=Model("Sac à dos ")
    
    # Variables binaires pour les projets (choisir ou non chaque projet)
    x=[model.addVar(vtype=GRB.BINARY, name=f"x{i}") for i in range(p)]
    
    # Contraintes de budget
    model.addConstr(quicksum(costs[i] * x[i] for i in range(p)) <= budget, "Budget")
    
    # Maximiser la somme des utilités sur tous les scénarios
    total_utility = 0
    for j in range(n):
        total_utility += quicksum(utilities[j][i] * x[i] for i in range(p))
    model.setObjective(total_utility, GRB.MAXIMIZE)
    
    # Résoudre le problème
    model.optimize()

# Fonction  pour calculer le temps moyen de résolution
def calculate_time(n_values, p_values, instances=10):  # 10 fois refaire le test instances
    results = {}
    
    for n in n_values:  # Parcourir les valeurs de n
        for p in p_values:  # Parcourir les valeurs de p
            total_time = 0
            for _ in range(instances):  # Résoudre pour plusieurs instances
                costs, utilities, budget = generate_instance(n, p)  # appel à la  generate_instance
                start_time = time.time()  # Noter le temps de début
                sac_a_dos(n, p, costs, utilities, budget)
                total_time+= time.time()-start_time  # Ajouter le temps écoulé
            results[(n, p)]=total_time /instances  # Calculer le temps moyen
    
    return results

# Calcul des temps moyens
average_times = calculate_time(n_values, p_values)

# Affichage des résultats
for (n, p), avg_time in average_times.items():
    print(f"Temps moyen pour {n} scénarios et {p} projets :{avg_time:.4f} s")
