from gurobipy import *

# Données du graphe
nodes = ['a', 'b', 'c', 'd', 'e', 'f','g']  
# Arcs
arcs = {('a', 'b'): 5, ('a', 'c'): 10,('a', 'd'): 2, ('b', 'c'): 4, ('b', 'd'): 1,
           ('b', 'e'): 4 ,('d','c'):1,('d', 'f'): 3,('c','f'):1,('c','e'):3,('e', 'g'): 1, ('f', 'g'): 1}

source, dest = nodes[0],nodes[-1]  # Source et destination

# Création du modèle
model = Model("graphe2_s1")

# Variables de décision : x_ij = 1 si l'arc (i, j) est utilisé, sinon 0
x = model.addVars(arcs.keys(), vtype=GRB.BINARY, name="x")

# Fonction objectif : minimiser le coût total
model.setObjective(sum(x[arc] * cost for arc, cost in arcs.items()), GRB.MINIMIZE)

# Contraintes de flux
for node in nodes:
    if node == source:  # Flux sortant de la source
        model.addConstr(sum(x[i, j] for i, j in arcs if i==node)==1)
    elif node == dest:  # Flux entrant dans la destination
        model.addConstr(sum(x[i, j] for i, j in arcs if j==node)==1)
    else:  # Flux équilibré pour les autres nœuds
        model.addConstr(sum(x[i, j] for i, j in arcs if i==node)==sum(x[i, j] for i, j in arcs if j == node))

# Résolution du modèle
model.optimize()

Z1_start=model.objVal


# Afficher les résultats
if __name__ == "__main__":  
    if model.status == GRB.OPTIMAL:
        print("Chemin le plus court trouvé :")
        for arc in arcs.keys():
            if x[arc].x > 0.5:  
                print(f"Arc {arc} utilisé avec coût {arcs[arc]}")
        print(f"Z1={Z1_start}")
    else:
        print("Pas de solution optimale trouvée.")
