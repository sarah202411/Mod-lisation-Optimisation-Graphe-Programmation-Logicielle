from gurobipy import *
from qst2_S2_A_GAUCHE import *
from qst2_S1_A_GAUCHE import *
# Données
arcs = {
    ('a', 'b'): (5, 3),  
    ('a', 'c'): (10, 4),  
    ('b', 'c'): (4, 2),  
    ('b', 'd'): (1, 3), 
    ('a', 'd'): (2, 6),  
    ('d', 'c'): (1, 4), 
    ('c', 'f'): (1, 2),  
    ('b', 'e'): (4, 6), 
    ('c', 'e'): (3, 2),  
    ('d', 'f'): (3, 5),  
    ('e', 'g'): (1, 1),   
    ('f', 'g'): (1, 1)   
}

# Liste des sommets dans le graphe
sommets = ['a', 'b', 'c', 'd', 'e', 'f','g']
scenarios = [0, 1]  # Exemple de deux scénarios
ts_opt = [Z1_start, Z2_start]  # Valeur optimale pour s1 et s2 trouvée déjà

scenario_1_costs = [costs[0] for costs in arcs.values()]  # Liste des coûts du scénario 1
scenario_2_costs = [costs[1] for costs in arcs.values()]  # Liste des coûts du scénario 2

# Création du modèle
model = Model("Minmax regret")

# Variables de décision
x = model.addVars(arcs.keys(), vtype=GRB.BINARY, name="x")
R = model.addVar(vtype=GRB.CONTINUOUS, name="R")  # Regret maximal

# Fonction objectif : minimiser le regret maximal
model.setObjective(R, GRB.MINIMIZE)

# Calcul du temps total ts(P) pour chaque scénario
for s in scenarios:
    model.addConstr(R >= quicksum(arcs[i, j][s] * x[i, j] for i, j in arcs.keys()) - ts_opt[s], f"regret_s{s}")

# Contraintes de connectivité (simplifiées ici, à ajuster)
source, dest = sommets[0], sommets[-1]
model.addConstr(quicksum(x[source, j] for i, j in arcs.keys() if i == source) == 1, "source")
model.addConstr(quicksum(x[i, dest] for i, j in arcs.keys() if j == dest) == 1, "destination")
for node in sommets[1:-1]:
    model.addConstr(quicksum(x[i, node] for i, j in arcs.keys() if j == node) == quicksum(x[node, j] for i, j in arcs.keys() if i == node), f"flow_{node}")

# Résolution
model.optimize()
# Résultats
if model.status == GRB.OPTIMAL:
    print(f"\nChemin robuste (minmax regret) :")
    
    # Initialisation des coûts totaux pour chaque scénario
    total_cost_scenario_1 = 0
    total_cost_scenario_2 = 0
    
    # Affichage des arcs sélectionnés et calcul des coûts totaux pour chaque scénario
    for i, j in arcs:
        if x[i, j].x > 0.5:
            print(f"Arc ({i}, {j}) sélectionné")
            # Ajouter les coûts pour chaque scénario
            total_cost_scenario_1 += arcs[i, j][0]  # Coût pour le scénario 1
            total_cost_scenario_2 += arcs[i, j][1]  # Coût pour le scénario 2
    
    # Calcul des regrets pour chaque scénario
    regret_scenario_1 = total_cost_scenario_1 - Z1_start  # Regret pour le scénario 1
    regret_scenario_2 = total_cost_scenario_2 - Z2_start  # Regret pour le scénario 2
    
    # Affichage des résultats
    print(f"\nLe z1* = {Z1_start}")
    print(f"Le z2* = {Z2_start}")
    # Affichage des coûts totaux pour chaque scénario
    print(f"Coût total pour le scénario 1 : {total_cost_scenario_1:.2f}")
    print(f"Coût total pour le scénario 2 : {total_cost_scenario_2:.2f}")
    # Affichage des regrets
    print(f"Regret pour le scénario 1 : {regret_scenario_1:.2f}")
    print(f"Regret pour le scénario 2 : {regret_scenario_2:.2f}")
    
    print(f"Valeur optimale de MinmaxRegret : {model.objVal:.2f}")

else:
    print("Pas de solution optimale trouvée.")

