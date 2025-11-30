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

def calculate_z_star(n, p, costs, utilities, budget):
   
    
    z_star_values = []
    
    # Résoudre le problème pour chaque scénario
    for scenario_idx in range(n):

        model = Model(f"Max_Scenario_{scenario_idx}")
        
        # Variables de décision : un binaire pour chaque projet
        x = [model.addVar(vtype=GRB.BINARY, name=f"x{i}") for i in range(p)]

        # Fonction objectif : maximiser l'utilité dans le scénario donné
        model.setObjective(quicksum(utilities[scenario_idx][i]*x[i] for i in range(p)), GRB.MAXIMIZE)

        # Contrainte de budget
        model.addConstr(quicksum(costs[i] * x[i] for i in range(p)) <= budget, "Budget")

        # Résolution du modèle
        model.optimize()

        # Récupérer z* et la solution binaire pour le scénario actuel
        z_star = 0
        for i in range(p):
            if x[i].x > 0.5:  # Si le projet i est sélectionné
                z_star += utilities[scenario_idx][i]

        z_star_values.append(z_star)  # Ajouter z_star pour ce scénario
    
    return z_star_values  # Retourner la liste complète des z* pour chaque scénario




# Fonction pour résoudre le problème de sac-à-dos min OWA
def sac_a_dos_min_owa(n, p, costs, utilities, budget):
    # Générer les poids décroissants pour OWA
    weights = [n - i for i in range(n)]
    # Générer les z_star pour chaque scénario (ici une somme maximale possible des utilités par scénario)
    z_star = calculate_z_star(n, p, costs, utilities, budget)

    # Créer le modèle Gurobi
    model = Model("minOWA_regrets")

    # Variables binaires pour l'affectation des projets (0 ou 1)
    x = model.addVars(p, vtype=GRB.BINARY, name="x")  # Projet sélectionné ou non

    # Variables continues pour les regrets associés à chaque scénario
    regrets = model.addVars(n, vtype=GRB.CONTINUOUS, name="regret")

    # Contraintes sur les regrets
    for i in range(n):
        model.addConstr(regrets[i] == z_star[i] - quicksum(utilities[i][j] * x[j] for j in range(p)),f"regret_scenario_{i}")
        model.addConstr(regrets[i] >= 0, f"positivite_regret_scenario_{i}")  # Regret non négatif

    # Contrainte de budget
    model.addConstr(quicksum(costs[j] * x[j] for j in range(p)) <= budget, "Budget")

    # Contraintes pour garantir l'ordre croissant des regrets
    for i in range(n - 1):
        model.addConstr(regrets[i] >= regrets[i + 1], f"tri_regrets_{i}") 

    # Fonction objectif : Minimiser l'OWA des regrets
    model.setObjective( quicksum(weights[i] * regrets[i] for i in range(n)),GRB.MINIMIZE)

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
                sac_a_dos_min_owa(n, p, costs, utilities, budget)  # Inclure les poids
                total_time += time.time() - start_time  # Ajouter le temps écoulé
            
            results[(n, p)] = total_time / instances  # Calculer le temps moyen
    
    return results

# Calcul des temps moyens
average_times = calculate_average_time(n_values, p_values)

# Affichage des résultats
for (n, p), avg_time in average_times.items():
    print(f"Temps moyen pour {n} scénarios et {p} projets : {avg_time:.4f} s")
