from gurobipy import *

# Données du problème
budget = 100  # Budget
nbprojets = 10  # Nombre de projets

# Matrice des coûts et des utilités
a = [
    [60, 10, 15, 20, 25, 20, 5, 15, 20, 60],  # Coûts des projets
    [70, 18, 16, 14, 12, 10, 8, 6, 4, 2],     # Utilités dans s1
    [2, 4, 6, 8, 10, 12, 14, 16, 18, 70]      # Utilités dans s2
]

# Vecteur des contraintes (b)
b = [100, float('inf'), float('inf')]  # Budget et contraintes sur u

# Meilleures valeurs dans chaque scénario (z*)

def calculate_z_star(scenario_idx):
    """
    Résout le problème maximin pour un scénario donné et retourne la meilleure valeur z*.
    scenario_idx : Index du scénario (1 pour s1, 2 pour s2).
    """
    # Création d'un modèle pour résoudre maximin pour le scénario donné
    model = Model(f"Max_Scenario_{scenario_idx}")

    # Variables de décision
    x = [model.addVar(vtype=GRB.BINARY, name=f"x{i}") for i in range(nbprojets)]

    # Fonction objectif : maximiser l'utilité dans le scénario donné
    model.setObjective(quicksum(a[scenario_idx][i] * x[i] for i in range(nbprojets)), GRB.MAXIMIZE)

    # Contrainte de budget
    model.addConstr(quicksum(a[0][i] * x[i] for i in range(nbprojets)) <= budget, "Budget")

    # Résolution du modèle
    model.optimize()

    # Récupération de z*
    solution_binaire=[]
    z_start=0
        # Affichage des projets sélectionnés
    for i in range(nbprojets):
        if x[i].x > 0.5:
            solution_binaire.append(1)
            z_start =z_start+a[scenario_idx][i]
        else : 
            solution_binaire.append(0)
    return z_start,solution_binaire

#les Z*
Z_star_1,solution_binaire_s1=calculate_z_star(1)
Z_star_2,solution_binaire_s2=calculate_z_star(2)


# Modèle d'optimisation
model = Model("MinmaxRegret")

# Variables binaires pour les projets
x = []
z=[]
for i in range(nbprojets):
    x.append(model.addVar(vtype=GRB.BINARY, name=f"x{i}"))
    
    # Variables pour les utilités z (s1 et s2)
    z.append(model.addVar(vtype=GRB.CONTINUOUS, name=f"z{i}"))

# Variable pour le regret maximal
g = model.addVar(vtype=GRB.CONTINUOUS, name="g")

# Mise à jour du modèle
model.update()

# Fonction objectif : Minimiser le regret maximal
model.setObjective(g, GRB.MINIMIZE)

# Contrainte de budget
model.addConstr(quicksum(a[0][i] * x[i] for i in range(nbprojets))<= b[0], "Budget")

# Contraintes sur les évaluations pour chaque scénario
model.addConstr(z[0]==quicksum(a[1][j]*x[j] for j in range(nbprojets)), f"Scénario_1_utilité")
model.addConstr(z[1]==quicksum(a[2][j]*x[j] for j in range(nbprojets)), f"Scénario_2_utilité")

    # Contrainte sur le regret maximal
model.addConstr(g >=Z_star_1-z[0], f"Regret_1")
model.addConstr(g >=Z_star_2-z[1], f"Regret_2")
# Résolution du modèle
model.optimize()



solution_binaire_regret=[]
z_s1=0
z_s2=0
    # Affichage des projets sélectionnés
for i in range(nbprojets):
    
    if x[i].x > 0.5:
        solution_binaire_regret.append(1)
        z_s1 =z_s1+a[1][i]
        z_s2 =z_s2+a[2][i]
    else : 
        solution_binaire_regret.append(0)

   
    # Affichage de la valeur de la fonction objectif MinmaxRegret
if __name__ == "__main__":
    # Affichage des résultats
    print("\nSolution optimale:")
    for i in range (nbprojets):
        print(f"Projet {i+1} sélectionné : {'Oui' if solution_binaire_regret[i] == 1 else 'Non'}")

    print("\nProjet sélectionné : " ,solution_binaire_regret)
    print("\nValeurs des utilités pour chaque scénario:")
    print("z(x*) = ", (z_s1, z_s2))
    
    print(f"\nLe maximum pris sur le scénario 1 est: z1*= {Z_star_1} avec la solution : {solution_binaire_s1}")
    print(f"\nLe maximum pris sur le scénario 2 est: z2*= {Z_star_2} avec la solution : {solution_binaire_s2}")
    
    print(f"\nLe regret r1 (Z1*-z1) : {Z_star_1-z_s1}")
    print(f"Le regret r2 (Z2*-z2) : {Z_star_2-z_s2}")
    
    print("\nValeur optimale de MinmaxRegret :", model.objVal)

