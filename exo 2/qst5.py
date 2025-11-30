from gurobipy import *
# Données
n = 10  # Nombre de projets
# Demander à l'utilisateur de saisir les poids pour l'OWA
w1 = float(input("Entrez le poids w1 : "))
w2 = float(input("Entrez le poids w2 (plus petit que w1) : "))
budget = 100  # Budget

# Matrice des contraintes (a)
a = [
    [60, 10, 15, 20, 25, 20, 5, 15, 20, 60],              # Coûts des projets
    [70, 18, 16, 14, 12, 10, 8, 6, 4, 2],       # Utilités dans le scénario 1
    [2, 4, 6, 8, 10, 12, 14, 16, 18, 70]        # Utilités dans le scénario 2
]

# Valeurs optimales pour les regrets
z_star=[118,112]  # Valeur optimale pour s1 s2     #déja trouver qst 2 exo 1
 

# Créer le modèle Gurobi
model=Model("minOWA_regrets")

# Variables binaires pour l'affectation des projets (0 ou 1)
b1 = model.addVars(n, vtype=GRB.BINARY, name="b1")  # Projet i affecté à s

# Variables continues pour les regrets
r1 = model.addVar(name="r1")
r2 = model.addVar(name="r2")


model.addConstr(r1 >= r2, "z_triée")


# Fonction objectif: Minimise le critère minOWA des regrets
model.setObjective(w1 * r1 + w2 * r2, sense=GRB.MINIMIZE)

# Contraintes


# Contrainte sur le calcul des regrets

model.addConstr(r1==z_star[0]- quicksum(a[1][i] * b1[i] for i in range(n)), "regret_s1")
model.addConstr(r2==z_star[1] - quicksum(a[2][i] * b1[i] for i in range(n)), "regret_s2")

# Contrainte de positivité des regrets
model.addConstr(r1 >= 0, "positivite_regret_s1")
model.addConstr(r2 >= 0, "positivite_regret_s2")



# Contrainte de budget
model.addConstr(quicksum(a[0][i] * b1[i] for i in range(n)) <= budget, "Budget_s1")

# Optimisation
model.optimize()

# Affichage des résultats


print(f"l'optimum de minOWA des regrets : {model.objVal}")
print(f"Valeur optimale de z1 : {z_star[0]-r1.x}, avec Regret  r1 :{r1.x}")
print(f"Valeur optimale de z2 : {z_star[1]-r2.x}, avec Regret  r2 :{r2.x}")
print(f"z(x*)=({z_star[0]-r1.x}, {z_star[1]-r2.x})")

solution_binaire=[]
for i in range(n):
   solution_binaire.append(int(round(b1[i].x)))
print("Projets sélectionnés : " ,solution_binaire)