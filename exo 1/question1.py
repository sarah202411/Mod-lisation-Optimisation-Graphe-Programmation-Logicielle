

from gurobipy import *


# Données du problème


# Nombre de projets
nbprojets = 10

# Matrice des contraintes (a)
a =[
    [60, 10, 15, 20, 25, 20, 5, 15, 20, 60],              # Coûts des projets
    [70, 18, 16, 14, 12, 10, 8, 6, 4, 2],       # Utilités dans le scénario 1
    [2, 4, 6, 8, 10, 12, 14, 16, 18, 70]        # Utilités dans le scénario 2
]

# Vecteur des second membres (b)
b=[100, float('inf'), float('inf')]  # Budget et contraintes sur g


# Modèle d'optimisation
model=Model("Maximin")

# Déclaration des variables de décision
x =[]  # Liste pour les variables binaires des projets
for i in range(nbprojets):
    x.append(model.addVar(vtype=GRB.BINARY, name=f"x{i}"))  # Variables pour les projets
g=model.addVar(vtype=GRB.CONTINUOUS, name="g")  # Variable pour la valeur de u (maxmin)

# Mise à jour du modèle pour intégrer les variables
model.update()

# Fonction objectif : Maximiser u
model.setObjective(g, GRB.MAXIMIZE)

# Définition des contraintes:

# Contrainte de budget
model.addConstr(quicksum(a[0][i] * x[i] for i in range(nbprojets)) <= b[0], "Budget")   

# Contrainte de maxmin pour le scénario 1
model.addConstr(g <= quicksum(a[1][i] * x[i] for i in range(nbprojets)), "Maxmin_scenario1")

# Contrainte de maxmin pour le scénario 2
model.addConstr(g <= quicksum(a[2][i] * x[i] for i in range(nbprojets)), "Maxmin_scenario2")


# Résolution du modèle
model.optimize()

# Affichage des résultats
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
   
    
 # Affichage de la valeur de la fonction objectif (maxmin)
if __name__ == "__main__":   
    if model.status == GRB.OPTIMAL:
        print("\nValeur de l'optimum de g (maxmin) :", model.objVal)
        print("Projets sélectionnés : ", solution_binaire)
        print(f"z(x*) = ({z_1}, {z_2})")
    else:
        print("Aucune solution optimale trouvée.")



