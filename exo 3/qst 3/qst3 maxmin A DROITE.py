from gurobipy import *


# Liste des arcs et leurs coûts pour les deux scénarios (scénario 1 et scénario 2)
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

# Modèle d'optimisation
model=Model("Maxmin")

# Déclaration des variables binaires pour chaque arc (x_ij = 1 si l'arc (i, j) est choisi, sinon 0)
x = {}
for (i, j) in arcs:
    x[(i, j)] = model.addVar(vtype=GRB.BINARY, name=f"x_{i}_{j}")

# Variable pour la valeur de g (maximin)
g=model.addVar(vtype=GRB.CONTINUOUS, name="g")

# Mise à jour du modèle
model.update()

# Fonction objectif : Maximiser g (maximin)
model.setObjective(g, GRB.MAXIMIZE)

# Contraintes

# 1. Conservation de flux (chaque sommet sauf la source et la destination)
for sommet in sommets:
    if sommet != sommets[0] and sommet !=sommets[-1]:  # Pas la source ('a') ni la destination ('f')
        model.addConstr(
            quicksum(x.get((i, sommet),0) for i in sommets if (i, sommet) in arcs)==quicksum(x.get((sommet, j),0) for j in sommets if (sommet, j) in arcs),
            name=f"Conservation_{sommet}" )

# Départ depuis la source (0 le premier de la liste sommets)
model.addConstr(quicksum(x[(sommets[0],j)] for j in sommets if (sommets[0],j) in arcs)==1, "Depart_source")

# Arrivée à la destination (-1 le dernier de la liste sommets)
model.addConstr(quicksum(x[(i,sommets[-1])] for i in sommets if (i,sommets[-1]) in arcs)==1, "Arrivee_destination")

#  Contrainte de maximin pour le scénario 1 (arcs[(i, j)][0] )
model.addConstr(g<=quicksum(arcs[(i, j)][0]*x[(i, j)] for (i, j) in arcs),"Maxmin_scenario1")

# Contrainte de maximin pour le scénario 2 (arcs[(i, j)][1] )
model.addConstr(g<=quicksum(arcs[(i, j)][1]*x[(i, j)] for (i, j) in arcs),"Maxmin_scenario2")

# Résolution du modèle
model.optimize()

# Affichage des résultats
if model.status == GRB.OPTIMAL:
    print("\nSolution optimale :")
    print(f"Valeur de g (maximin) : {model.objVal}")
    
    # Affichage des arcs sélectionnés
    chemin_optimal = []
    for (i, j) in arcs:
        if x[(i, j)].x > 0.5:
            chemin_optimal.append((i, j))
            print(f"Arc ({i}, {j}) sélectionné")
    
    print("\nChemin optimal : ", chemin_optimal)
else:
    print("Aucune solution optimale trouvée.")
