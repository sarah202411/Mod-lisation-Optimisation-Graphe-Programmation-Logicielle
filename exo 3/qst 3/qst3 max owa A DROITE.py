from gurobipy import *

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
ks = [2,4,8,16]  # Valeurs de k à tester

# Résultats
results = {}

for k in ks:
    # Poids OWA pour le k actuel
    weights = [k, 1]

    # Création du modèle
    model = Model(f"max owa")

    # Variables
    x = model.addVars(arcs, vtype=GRB.BINARY, name="x")  # Variables pour les arcs
    ts = model.addVars(2, vtype=GRB.CONTINUOUS, name="ts")  # Coût total pour chaque scénario
    z = model.addVars(2, vtype=GRB.CONTINUOUS, name="z")  # Valeurs triées

    # Fonction objectif : max OWA
    model.setObjective(weights[0]*z[0]+weights[1]*z[1], GRB.MAXIMIZE)

    # Contraintes de connectivité
    for sommet in sommets:
        if sommet not in [sommets[0], sommets[-1]]:
            model.addConstr(
                sum(x[arc] for arc in arcs if arc[1]==sommet)==sum(x[arc] for arc in arcs if arc[0]==sommet),
                name=f"connectivite_{sommet}"
            )

    # Calcul des coûts des chemins
    for s in range(2):
        model.addConstr(
            ts[s] == quicksum(arcs[arc][s]*x[arc] for arc in arcs),
            name=f"cout_total_scenario_{s}" )

    # Contraintes sur les valeurs triées
    for s in range(2):
        model.addConstr(z[s]<=ts[s], name=f"tri_{s}")
    model.addConstr(z[0] <= z[1], name="ordre_croissant")

    # Résolution
    model.optimize()

    # Enregistrement des résultats pour k
    if model.status == GRB.OPTIMAL:
        selected_arcs = [arc for arc in arcs if x[arc].x > 0.5]
        results[k] = {
            "objective_value": model.objVal,
            "selected_arcs": selected_arcs
        }
    else:
        results[k] = {
            "objective_value": None,
            "selected_arcs": []
        }

# Affichage des résultats
print("\nRésultats pour différentes valeurs de k :")
for k, result in results.items():
    print(f"\nk = {k}")
    print(f"Valeur de la fonction objectif : {result['objective_value']}")
    print("Arcs sélectionnés :", result['selected_arcs'])
