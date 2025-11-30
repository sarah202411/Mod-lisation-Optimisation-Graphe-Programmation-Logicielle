
from gurobipy import *

# Données du graphe
nodes = ['a', 'b', 'c', 'd', 'e', 'f']  # Liste des nœuds
arcs = {('a', 'b'): 3, ('a', 'c'): 1, ('b', 'c'): 1, ('b', 'd'): 4,
        ('c','d'):1,('b','f'):5,('b','e'):2,('c', 'e'):7, ('d', 'f'):2, ('e', 'f'):2}  # Arcs avec coûts

source, dest = nodes[0],nodes[-1]  # Source et destination

# Création du modèle
model = Model("graphe1_s2")

# Variables de décision : x_ij = 1 si l'arc (i, j) est utilisé, sinon 0
x = model.addVars(arcs.keys(), vtype=GRB.BINARY, name="x")

# Fonction objectif : minimiser le coût total
model.setObjective(sum(x[arc] * cost for arc, cost in arcs.items()), GRB.MINIMIZE)

# Contraintes de flux
for node in nodes:
    if node == source:  # Flux sortant de la source
        model.addConstr(sum(x[i, j] for i, j in arcs if i == node) == 1)
    elif node == dest:  # Flux entrant dans la destination
        model.addConstr(sum(x[i, j] for i, j in arcs if j == node) == 1)
    else:  # Flux équilibré pour les autres nœuds
        model.addConstr(sum(x[i, j] for i, j in arcs if i == node) ==
                        sum(x[i, j] for i, j in arcs if j == node))

# Résolution du modèle
model.optimize()
Z2_start=model.objVal


# Afficher les résultats
if __name__ == "__main__":  
    if model.status == GRB.OPTIMAL:
        print("Chemin le plus court trouvé :")
        for arc in arcs.keys():
            if x[arc].x > 0.5:  
                print(f"Arc {arc} utilisé avec coût {arcs[arc]}")
        print(f"Z2={Z2_start}")
    else:
        print("Pas de solution optimale trouvée.")
