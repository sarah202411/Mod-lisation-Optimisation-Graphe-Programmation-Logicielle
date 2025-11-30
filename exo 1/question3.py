from gurobipy import *
import matplotlib.pyplot as plt
from question1 import *
from question2 import *


# Données du problème
budget = 100  # Budget
nbprojets = 10  # Nombre de projets

# Matrice des coûts et des utilités
a = [
    [60, 10, 15, 20, 25, 20, 5, 15, 20, 60],  # Coûts des projets
    [70, 18, 16, 14, 12, 10, 8, 6, 4, 2],     # Utilités dans s1 (z1)
    [2, 4, 6, 8, 10, 12, 14, 16, 18, 70]      # Utilités dans s2 (z2)
]



# calcule des points corréspondants à z_start
z_s12=0
z_s21=0
for i in range(nbprojets):
    z_s12=solution_binaire_s1[i]*a[2][i]+z_s12
    z_s21=solution_binaire_s2[i]*a[1][i]+z_s21


 
print("\nz(x*)= ", (z_1, z_2),"Valeur optimale de maxmin, \nAvec la solution :",solution_binaire)
print("z(x'*)= ", (z_s1, z_s2),"Valeur optimale de minmax regret , \navec la solution : ", solution_binaire_regret)
print("z(x1*)= ", (Z_star_1,z_s12 ),"Valeur optimale de maximisation en tenant compte que du 1 er scénario,\navec la solution :",solution_binaire_s1 )
print("z(x2*)= ", (z_s21,Z_star_2),"Valeur optimale de maximisation en tenant compte que du 2eme scénario, \navec la solution :",solution_binaire_s2)



# Tracer la droite entre z(x1*) et z(x2*)
plt.figure(figsize=(8, 6))
plt.plot(
    [Z_star_1, z_s21], 
    [z_s12, Z_star_2], 
    'k--', 
    label="Droite entre z(x1*) et z(x2*)"
)

# Tracer les points
points = {
    "z(x1*)": (Z_star_1, z_s12),
    "z(x2*)": (z_s21, Z_star_2),
    "z(x*)": (z_1, z_2),
    "z(x'*)": (z_s1, z_s2)
}

for label, (x, y) in points.items():
    plt.scatter(x, y, label=f"{label} ({x},{y})")
    plt.text(x + 2, y, f"{label})", fontsize=9)

# Ajouter les axes, le titre et la légende
plt.axhline(0, color='gray', linewidth=0.5)
plt.axvline(0, color='gray', linewidth=0.5)
plt.xlabel("z1")
plt.ylabel("z2")
plt.title("Représentation des points dans le plan (z1, z2)")
plt.grid(True)
plt.legend()
plt.show()


#------------------------La moyenne pondérée--------------------------------------------


# Demander à l'utilisateur de saisir les poids pour l'OWA
w1 = float(input("Entrez le poids w1 : "))
w2 = float(input("Entrez le poids w2 : "))


# Modèle d'optimisation
model =Model("Maxmoy")

# Variables binaires pour chaque projet (0 ou 1)
x = [model.addVar(vtype=GRB.BINARY, name=f"x{i}") for i in range(nbprojets)]

# Variables pour les valeurs de z1 et z2
z1=model.addVar(vtype=GRB.CONTINUOUS, name="z1")
z2=model.addVar(vtype=GRB.CONTINUOUS, name="z2")

# Contrainte de budget
model.addConstr(quicksum(a[0][i] * x[i] for i in range(nbprojets)) <= budget, "Budget")

# Calcul des valeurs de z1 et z2
model.addConstr(z1==sum(a[1][i] * x[i] for i in range(nbprojets)), "z1")
model.addConstr(z2==sum(a[2][i] * x[i] for i in range(nbprojets)), "z2")


# Fonction objectif : Maximiser moyenne pondér
model.setObjective(w1*z1+w2*z2, GRB.MAXIMIZE)

# Résolution du modèle
model.optimize()

# Affichage des résultats

solution_binaire = []
z1_value = z1.X  
z2_value = z2.X  
    
    # Affichage des projets sélectionnés
for i in range(nbprojets):
   if x[i].X > 0.5:
     solution_binaire.append(1)
   else:
     solution_binaire.append(0)

    
    # Affichage des valeurs z1, z2 et max moyenne pondéré
print(f"\nValeurs : z1 = {z1_value}, z2 = {z2_value}")
print(f"Valeur de la moyenne pondéré max : {model.objVal}")



