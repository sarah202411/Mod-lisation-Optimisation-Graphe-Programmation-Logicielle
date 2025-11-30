from gurobipy import *

# Création du modèle
model = Model("primal_problem")

# Variables
n = 6  # Nombre de variables
z = [2, 7, -3, 2, -3, -1]  # Valeurs de z

# Initialisation des variables pour stocker les résultats
optimal_k = None
optimal_obj_val = float("inf")
optimal_solution = None

# Essayer différentes valeurs de k (de 1 à n)
for k in range(1, n + 1):
    # Création d'un nouveau modèle à chaque itération pour chaque k
    model = Model("primal_problem")
    
    # Variables binaires a_{ik}
    a = model.addVars(n, vtype=GRB.BINARY, name="a")
    
    # Fonction objectif
    model.setObjective(sum(a[i] * z[i] for i in range(n)), GRB.MINIMIZE)
    
    # Contrainte : la somme des a_{ik} doit être égale à k
    model.addConstr(sum(a[i] for i in range(n)) == k)
    
    # Résoudre le problème
    model.optimize()
    
    # Vérifier si une solution optimale a été trouvée
    if model.status == GRB.OPTIMAL:
        if model.objVal < optimal_obj_val:  # Vérifier si la solution est meilleure
            optimal_k = k
            optimal_obj_val = model.objVal
            optimal_solution = [a[i].x for i in range(n)]
            
# Afficher les résultats
if optimal_k is not None:
    print(f"Nombre optimal de k: {optimal_k}")
    print(f"Solution optimale:")
    for i in range(n):
        print(f"a_{i+1} = {optimal_solution[i]}")
    print(f"Valeur de l'optimum de la fonction objectif: {optimal_obj_val}")
else:
    print("Aucune solution optimale trouvée.")
