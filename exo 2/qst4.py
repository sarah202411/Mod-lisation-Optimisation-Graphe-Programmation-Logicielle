from gurobipy import *

# Données du problème
budget = 100  # Budget

# Nombre de projets
nbprojets = 10

# Matrice des contraintes (a)
a = [
    [60, 10, 15, 20, 25, 20, 5, 15, 20, 60],              # Coûts des projets
    [70, 18, 16, 14, 12, 10, 8, 6, 4, 2],       # Utilités dans le scénario 1
    [2, 4, 6, 8, 10, 12, 14, 16, 18, 70]        # Utilités dans le scénario 2
]

# Demander les poids OWA à l'utilisateur
n=2     # Nbre de scénario
weights = []

print(f"Entrez {n} poids OWA :")
for i in range(n):
    poids = float(input(f"Poids {i+1} : "))
    weights.append(poids)

# Création du modèle
model = Model("max_owa")

# Variables
x = model.addVars(nbprojets, vtype=GRB.BINARY, name="x")  # Sélection des projets
r = model.addVars(n, vtype=GRB.CONTINUOUS, name="rk")  # Utilités triées
b = model.addVars(2, n, vtype=GRB.CONTINUOUS, name="bik", lb=0)  # Variables auxiliaires

# Fonction objectif
K_values = [1, 2]  # Les valeurs de K 
model.setObjective(sum((weights[k]-weights[k + 1]) * (K*r[k]-sum(b[i, k] for i in range(2)))  for k in range(n - 1) for K in K_values ),  GRB.MAXIMIZE)

# Contraintes
# Relation entre r_k, b_ik et z_i(x)
for i in range(n):  # 2 scénarios
    for k in range(n):  
        model.addConstr( r[k] - b[i, k] <= sum((a[1] if i == 0 else a[2])[j] * x[j] for j in range(nbprojets)), name=f"constr_{i}_{k}" )

# Budget
model.addConstr(sum(a[0][j] * x[j] for j in range(nbprojets)) <= budget, "Budget")

# Résolution
model.optimize()

# Résultats

print("\nSolution optimale:")
solution_binaire=[]

z_1=0
z_2=0
    # Affichage des projets sélectionnés
for i in range(nbprojets):
    
    if x[i].x > 0.5:
        solution_binaire.append(1)
        z_1 =z_1+a[1][i]
        z_2 =z_2+a[2][i]
    else : 
        solution_binaire.append(0)
    print(f"Projet {i+1} sélectionné : {'Oui' if x[i].x > 0.5 else 'Non'}")
   

if __name__ == "__main__":   

    print("Projet sélectionné : " ,solution_binaire)
    print("Valeur de la fonction objectif :", model.objVal)
    print("z(x*) = ", (z_1, z_2))

