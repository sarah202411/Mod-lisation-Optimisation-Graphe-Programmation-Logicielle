from gurobipy import *
from qst2_S2_A_GAUCHE import *
from qst2_S1_A_GAUCHE import *

# Données du problème
arcs = {
    ('a','b'): (5,3),  
    ('a','c'): (10,4),  
    ('b','c'): (4,2),  
    ('b','d'): (1,3), 
    ('a','d'): (2,6),  
    ('d','c'): (1,4), 
    ('c','f'): (1,2),  
    ('b','e'): (4,6), 
    ('c','e'): (3,2),  
    ('d','f'): (3,5),  
    ('e','g'): (1,1),   
    ('f','g'): (1,1)   
}

# Liste des sommets dans le graphe
sommets = ['a','b','c','d','e','f','g']
ks = [2, 4, 8, 16]  # Valeurs de k à tester
ts_opt = [Z1_start, Z2_start]  # Valeur optimale pour s1 et s2 trouvée déjà

# Résultats
results = {}

# Création du modèle
model = Model(f"min_owa_regret")

# Variables
x = model.addVars(arcs, vtype=GRB.BINARY, name="x")  # Variables pour les arcs
ts = model.addVars(2, vtype=GRB.CONTINUOUS, name="ts")  # Coût total pour chaque scénario
regrets = model.addVars(2, vtype=GRB.CONTINUOUS, name="regrets")  # Regrets
z = model.addVars(2, vtype=GRB.CONTINUOUS, name="z")  # Regrets triés

for k in ks:
    # Poids OWA pour le k actuel
    weights = [k, 1]

    # Fonction objectif : minimisation des regrets OWA
    model.setObjective(weights[0] * z[0] + weights[1] * z[1], GRB.MINIMIZE)

    # Contraintes de connectivité
    for sommet in sommets:
        if sommet not in [sommets[0], sommets[-1]]:  # Exclure les sommets de départ et d'arrivée
            model.addConstr(
                sum(x[arc] for arc in arcs if arc[1] == sommet) == 
                sum(x[arc] for arc in arcs if arc[0] == sommet),  
                name=f"connectivite_{sommet}"
            )

    # Calcul des coûts des chemins (pour chaque scénario)
    for s in range(2):
        model.addConstr(
            ts[s] == quicksum(arcs[arc][s] * x[arc] for arc in arcs),
            name=f"cout_total_scenario_{s}"
        )

    # Calcul des regrets
    for s in range(2):
        model.addConstr(regrets[s] == ts[s] - ts_opt[s], name=f"regret_scenario_{s}")

    # Tri des regrets : z[0] >= z[1] (ordre décroissant)
    model.addConstr(z[0] >= z[1], name="ordre_decroissant")

    # Contrainte z ≥ regrets_s
    for s in range(2):
        model.addConstr(z[s] >= regrets[s], name=f"constrainte_z_vs_regrets_{s}")

    # Résolution
    model.optimize()

    # Enregistrement des résultats pour k
    if model.status == GRB.OPTIMAL:
        selected_arcs = [arc for arc in arcs if x[arc].x > 0.5]
        
        # Calcul explicite du tri des regrets
        sorted_regrets = sorted([regrets[s].x for s in range(2)], reverse=True)
        
        results[k] = {
            "objective_value": model.objVal,
            "selected_arcs": selected_arcs,
            "regrets": [regrets[s].x for s in range(2)],
            "sorted_regrets": sorted_regrets,
            "weights_and_regrets": [weights[0] * sorted_regrets[0] + weights[1] * sorted_regrets[1]]
        }
    else:
        results[k] = {
            "objective_value": None,
            "selected_arcs": [],
            "regrets": [],
            "sorted_regrets": [],
            "weights_and_regrets": []
        }

# Affichage des résultats
print("\nRésultats pour différentes valeurs de k :")
for k, result in results.items():
    print(f"\nk = {k}")
    print(f"Valeur de la fonction objectif : {result['objective_value']}")
    print("Arcs sélectionnés :", result['selected_arcs'])
    print("Regrets calculés :", result['regrets'])
    print("Regrets triés :", result['sorted_regrets'])
    print(f"Poids et regrets combinés (w1*r1+w2*r2) : {result['weights_and_regrets']}")
