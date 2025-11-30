from gurobipy import *


# Création d'un modèle
model = Model("maximization_problem")


# Définition du vecteur L
L = [2, 9, 6, 8, 5, 4]

# Initialisation du vecteur z
z = [0] * len(L)

# Calcul de chaque composante de z
z[0] = L[0]  # L1 = z1

for k in range(1, len(L)):
    z[k] = L[k] - sum(z[:k])  # Lk = sum(z[1:k]) pour k >= 1



# Définir les variables
k = 6  # Le nombre de variables b_i ( b_1 à b_6)
r = model.addVar(lb=0, name="r")  # Variable r, avec lb=0 (r >= 0)

# Variables b_1, b_2, ..., b_k
b = model.addVars(k, lb=0, name="b")  # b_i >= 0 pour i = 1, ..., k

k = model.addVar(lb=1, ub=6, vtype=GRB.INTEGER, name="k")
# Fonction objectif : maximiser r - somme(b_i) pour i=1 à k
model.setObjective(k*r - sum(b[i] for i in range(k)), GRB.MAXIMIZE)

# Ajouter les contraintes : r - b_i <= valeur spécifique
model.addConstr(r - b[0] <=z[0], "Constr1")  # r - b1 <= 2
model.addConstr(r - b[1] <=z[1], "Constr2")  # r - b2 <= 7
model.addConstr(r - b[2] <=z[2], "Constr3")  # r - b3 <= -3
model.addConstr(r - b[3] <=z[3], "Constr4")  # r - b4 <= 2
model.addConstr(r - b[4] <=z[4], "Constr5")  # r - b5 <= -3
model.addConstr(r - b[5] <=z[5], "Constr6")  # r - b6 <= -1

# Optimisation du modèle
model.optimize()

# Calcul et affichage des résultats
if model.status == GRB.OPTIMAL:
   # Affichage du vecteur z
    print("Vecteur z:", z)
    print(f"Solution optimale trouvée :")
    print(f"Valeur optimale de r : {r.X}")
    total_b_sum = sum(b[i].X for i in range(k))  # Somme des b_i
    print(f"somme des b_i: {total_b_sum}")
    
    
    for i in range(k):
        print(f"Valeur optimale de b_{i+1} : {b[i].X}")
    
    # Calcul de l'optimum (r - somme des b_i)
    optimum = r.X - total_b_sum
    print(f"Optimum calculé (r - somme(b_i)) : {optimum}")
else:
    print("Aucune solution optimale trouvée.")

