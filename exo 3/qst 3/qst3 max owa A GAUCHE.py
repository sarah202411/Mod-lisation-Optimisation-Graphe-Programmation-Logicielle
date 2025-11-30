from gurobipy import *

# Données
arcs = {
    ('a','b'): (4,3),
    ('a','c'): (5,1),
    ('b','c'): (2,1),
    ('b','d'): (1,4),
    ('c','d'): (5,1),
    ('b','f'): (7,5),
    ('b','e'): (2,2),
    ('c','e'): (2,7),
    ('d','f'): (3,2),
    ('e','f'): (5,2)
}

sommets = ['a','b','c','d','e','f']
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
            name=f"cout_total_scenario_{s}"
        )

    # Contraintes sur les valeurs triées
    for s in range(2):
        model.addConstr(z[s] <= ts[s], name=f"tri_{s}")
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
