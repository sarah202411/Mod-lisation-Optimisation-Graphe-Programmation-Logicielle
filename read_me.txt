Pour que tout marche bien, Priére de laisser les scripts dans leurs dossiers correspondants 
- Installer Gurobi, et importer la bibliothéque.
Explication détaillé de chaque code:

Exercice 1:
-----------

Question 1:
----------
- Contexte du problème
* Objectif général : Trouver un ensemble de projets à financer (parmi 10) qui maximise la valeur minimale des "utilités" obtenues à travers deux scénarios possibles. C'est un problème d'optimisation max-min, où l'objectif est de garantir une performance optimale dans le pire cas.
* Paramètres donnés :
Nombre de projets : 10.
Coûts des projets (première ligne de a).
Utilités des projets pour deux scénarios différents (deuxième et troisième lignes de a).
Budget : Limité à 100 (contrainte).
Les scénarios imposent que la valeur minimale g  doit  être inférieure ou égale aux utilités calculées dans chaque scénario.
* Variables :
xi  : Variable binaire (0 ou 1), indiquant si le projet 𝑖 est sélectionné.
g : Variable continue représentant la valeur minimale que l'on souhaite maximiser.

- Fonctionnement détaillé
1. Création du modèle
Le modèle est initialisé en tant que problème d'optimisation avec le nom "Maximin". Cela permet d'organiser les contraintes et les variables dans une structure claire pour Gurobi.
2. Déclaration des variables
- Variables binaires 𝑥𝑖  : Pour chaque projet 𝑖, une variable binaire est créée. Si 𝑥𝑖=1, cela signifie que le projet 𝑖 est sélectionné ; sinon, 𝑥𝑖=0.
- Variable  𝑔 :Elle représente la valeur minimale des utilités dans les deux scénarios. L'objectif sera de maximiser cette valeur 𝑔.
3. Définition de la fonction objectif
- L'objectif est de maximiser 𝑔 :ceci signifie que l'on cherche à maximiser la plus petite utilité réalisable parmi les scénarios.
4. Ajout des contraintes
4.1 Contrainte de budget
- La somme des coûts des projets sélectionnés ne doit pas dépasser le budget disponible (b[0]=100), "quicksum" additionne les coûts des projets sélectionnés (𝑥𝑖 ).
4.2 Contraintes max-min pour les deux scénarios
- Pour garantir que 𝑔 est inférieur ou égal aux utilités obtenues dans chaque scénario on a ajouté deux containtes.
5. Résolution du problème
- Le solveur Gurobi est utilisé pour trouver une solution optimale au problème d'optimisation (xi =projets sélectionnés et g= valeur minimale atteinte).
6. Affichage des résultats
- Le code parcourt les projets pour déterminer lesquels ont été sélectionnés (𝑥𝑖>0.5).
- Il calcule également les utilités totales obtenues dans chaque scénario (𝑧1  et 𝑧2 ).
- Enfin, il affiche :La valeur optimale de 𝑔,la liste des projets sélectionnés,les utilités obtenues dans les scénarios.

Question 2 :
------------
- Contexte du problème :
* Objectif principal : Sélectionner un sous-ensemble de projets pour maximiser les utilités tout en respectant un budget.
* Scénarios : Chaque projet a des utilités différentes dans deux scénarios (Scénario 1 et Scénario 2). L'idée est de minimiser le regret maximal entre les scénarios.
* Regret : Le regret d'un scénario est défini comme la différence entre la meilleure utilité possible pour ce scénario (𝑍*) et l'utilité obtenue avec la solution proposée.
* Minimax regret : L'objectif final est de minimiser le maximum des regrets pour les deux scénarios.

- Fonctionnement détaillé
1.Calcul des meilleures utilités Z*:La fonction calculate_z_star(scenario_idx) :
    - Calcule la meilleure utilité possible (Z*) pour un scénario donné (1 ou 2).
    - Pour cela, elle :
                  - Crée un modèle Gurobi pour maximiser l'utilité (Z*).
                  - Ajoute la contrainte de budget.
                  - Résout le problème avec la méthode d'optimisation.
                  - Renvoie la valeur optimale Z*  et les projets associés.

2.Modélisation du problème Minimax Regret
    - Variables de décision :
                          - 𝑥𝑖  : Variable binaire (1 si le projet 𝑖 est sélectionné, 0 sinon).
                          - 𝑧𝑠 : Utilité totale obtenue pour chaque scénario 𝑠.
                          - 𝑔 : Représente le regret maximal (à minimiser).
    - Fonction objectif :
                          - Minimiser 𝑔, le regret maximal entre les deux scénarios.
    - Contraintes :
                          - Budget : La somme des coûts des projets sélectionnés ne doit pas dépasser le budget.
                          - Calcul des utilités : Pour chaque scénario, 𝑧𝑠=∑𝑎[𝑠][𝑗]⋅𝑥[𝑗]
                          - Regrets :𝑔≥𝑍∗−𝑧[𝑠], pour garantir que 𝑔 couvre les regrets de chaque scénario.

3.Résolution et Extraction des résultats
    - Résolution : Une fois les contraintes définies, Gurobi résout le problème pour trouver la solution optimale qui minimise le regret maximal.

    - Extraction des résultats : Le code extrait :
                          - Les projets sélectionnés (𝑥𝑖=1).
                          - Les utilités obtenues pour chaque scénario (𝑧𝑠 ).
                          - Les regrets pour chaque scénario (Z*−𝑧𝑠 ).
                          - La valeur optimale de 𝑔 (le regret maximal minimisé).


Question 3:
----------

1. Objectif du code
- L'objectif du code est de sélectionner un sous-ensemble de projets à financer, en respectant un budget limité, tout en maximisant les utilités obtenues dans deux scénarios différents. Ce problème d'optimisation est multi-objectif, car il cherche à équilibrer les gains dans deux scénarios tout en respectant la contrainte du budget.

2. Description des données
- Coût : Le coût d'un projet .
- Utilité dans le scénario 1 (z1) : Le gain ou la satisfaction obtenue dans le premier scénario si le projet est financé.
- Utilité dans le scénario 2 (z2) : Le gain ou la satisfaction obtenue dans le deuxième scénario si le projet est financé.

3. Optimisation du budget
- L'algorithme doit choisir les projets à financer en fonction des coûts et des utilités pour maximiser une combinaison des utilités dans les deux scénarios, tout en ne dépassant pas le budget disponible.

4. Méthode utilisée
Le code utilise le solveur d'optimisation Gurobi pour résoudre ce problème de manière mathématique. Il s'agit d'un problème de programmation linéaire mixte , car on devait prendre des décisions binaires (sélectionner ou non un projet) tout en maximisant ou en minimisant des valeurs continues (les utilités dans les deux scénarios).

5. Étapes principales du calcul
Calcul des valeurs de z1 et z2 : Une fois que le modèle est résolu, les utilités pour chaque scénario (z1 et z2) sont calculées en fonction des projets sélectionnés.
Résolution du modèle : Gurobi utilise des techniques d'optimisation pour trouver la meilleure combinaison de projets à financer en fonction de la contrainte de budget et de la maximisation des utilités.

6. Représentation graphique
Le code inclut également une visualisation graphique qui trace les résultats des différentes solutions obtenues (en tenant compte des différents scénarios). Les points sont tracés sur un plan (z1, z2) pour montrer comment les différentes solutions se comparent en termes d'utilité dans les deux scénarios.

7. La moyenne pondérée (OWA)
Une autre approche utilisée dans ce projet est la moyenne pondérée des utilités dans les deux scénarios. Le modèle optimise une combinaison des utilités en fonction de poids attribués à chaque scénario (w1 et w2). L'utilisateur entre ces poids pour ajuster l'importance de chaque scénario dans l'optimisation finale.


Question 4:
-----------
1. Objectif du projet
- L'objectif du projet est de résoudre un problème d'optimisation où l'on doit sélectionner des projets tout en respectant un budget limité et en maximisant la somme des utilités associées à ces projets, à travers plusieurs scénarios. Le problème se présente sous forme de sac-à-dos robuste, car la solution doit être optimale dans différents scénarios (c'est-à-dire qu'elle doit bien performer, quel que soit le scénario pris en compte).

2. Variables
- n_values : Cette liste contient les différentes valeurs pour n, qui représente le nombre de scénarios. Il y a trois valeurs possibles : 5, 10, et 15.
- p_values : Cette liste contient les différentes valeurs pour p, qui représente le nombre de projets. Les valeurs possibles sont 10, 15, et 20.

3. Génération d'instances aléatoires
- La fonction generate_instance(n, p) génère des instances aléatoires du problème :
   - Coûts des projets : Chaque projet a un coût aléatoire entre 1 et 100.
   - Utilités des projets dans chaque scénario : Pour chaque scénario, chaque projet a une utilité aléatoire entre 1 et 100.
- Budget : Le budget est fixé à 50% de la somme des coûts des projets. Cela signifie qu'on ne peut sélectionner que des projets dont le coût total ne dépasse pas ce budget.

4. Modèle d'optimisation (Sac-à-dos robuste)
- La fonction sac_a_dos(n, p, costs, utilities, budget) définit un modèle d'optimisation dans Gurobi, visant à résoudre le problème de sac-à-dos pour les instances générées.
      - Variables binaires : Une variable binaire est créée pour chaque projet (x[i]). Si x[i] = 1, cela signifie que le projet i est sélectionné, sinon il ne l'est pas.

      - Contraintes de budget : Une contrainte est ajoutée pour garantir que la somme des coûts des projets sélectionnés ne dépasse pas le budget alloué.

      - Objectif d'optimisation : L'objectif est de maximiser la somme des utilités. Cela signifie que le modèle cherchera à sélectionner les projets qui offrent la plus grande utilité, tout en respectant la contrainte budgétaire. 

5. Calcul du temps moyen de résolution
- La fonction calculate_time(n_values, p_values, instances=10) est utilisée pour mesurer le temps moyen nécessaire pour résoudre le problème pour différentes valeurs de n (scénarios) et p (projets). Elle fonctionne de la manière suivante :
     - Pour chaque combinaison de n et p, la fonction résout le problème plusieurs fois (ici 10 fois par défaut).
     - À chaque itération, une instance aléatoire du problème est générée et résolue.
     - Le temps de résolution est mesuré à chaque exécution et ajouté au total pour cette combinaison de n et p.
     - À la fin, le temps moyen de résolution est calculé en divisant le temps total par le nombre d'instances testées.

6. Affichage des résultats
- Une fois le calcul des temps de résolution effectué, les résultats sont affichés pour chaque combinaison de n et p avec le temps moyen de résolution pour chaque cas.

Exercice2:
---------
Question 2: Explication du code du dual
---------

1. Initialisation et préparation des données
- Création du modèle Gurobi : Cela crée un modèle d'optimisation nommé "maximization_problem".
- Définition du vecteur L : L est une liste contenant des valeurs initiales (données du problème).
- Initialisation et calcul du vecteur z :
       - z est un vecteur (liste) initialisé avec des zéros.
       - La première composante de z est égale à la première valeur de L.
       - Pour chaque composante suivante, z[k] est calculé comme la différence entre L[k] et la somme des éléments précédents de z. Cela permet de transformer les valeurs de L en un nouveau vecteur z.

2. Définition des variables du modèle
- Nombre de variables b " k=6":  k correspond au nombre de variables de décision dans le modèle (égale à la taille du vecteur L).
- Variable r : Une variable continue r est définie avec une borne inférieure de 0 (r >= 0).
- Variables b_i : b est un ensemble de variables (b_1, b_2, ..., b_6), chacune ayant une borne inférieure de 0 (b_i >= 0). Ces variables sont définies à l'aide de addVars de Gurobi.

3. Définition de la fonction objectif
- La fonction objectif cherche à maximiser r - somme(b_i), où la somme est calculée sur toutes les variables b_i.

4. Ajout des contraintes
- Les contraintes imposées au modèle sont basées sur le vecteur z :
            - Pour chaque composante z[k] (de 0 à 5), il y a une contrainte associée : r - b[k] <= z[k].
     - Ces contraintes limitent la valeur de r en fonction des variables b et des valeurs calculées dans z.

5. Optimisation
- Le modèle est résolu à l'aide de la méthode suivante : model.optimize().

6. Affichage des résultats
- Si une solution optimale est trouvée, les résultats sont affichés :
     - Le vecteur z.
     - La valeur optimale de r.
     - Les valeurs optimales de chaque b_i.
     - La somme totale des b_i (somme des b_i).
     - L'optimum calculé comme r - somme(b_i).

Question 4:
----------
1. Importation de Gurobi
- Ce code importe les bibliothèques nécessaires de Gurobi.

2. Définition des données
- budget : Le budget total disponible pour sélectionner les projets.
- nbprojets : Le nombre de projets candidats.
- a : Une matrice contenant :
      - Ligne 1 : Coûts des projets (les ressources nécessaires pour chaque projet).
      - Ligne 2 : Utilités des projets dans le scénario 1.
      - Ligne 3 : Utilités des projets dans le scénario 2.

3. Saisie des poids OWA
- n : Nombre de scénarios.
- weights : Poids associés à chaque scénario dans la méthode OWA (Ordered Weighted Averaging).
- Saisie utilisateur : L'utilisateur doit fournir deux poids OWA qui pondéreront les scénarios lors de l'évaluation.

4. Création du modèle
- Un modèle Gurobi est créé et nommé "max_owa".

5. Déclaration des variables
- x : Variables binaires (0 ou 1) qui indiquent si un projet est sélectionné (x[j]=1) ou non (x[j]=0).
- r : Variables continues représentant les utilités triées par scénario (méthode OWA).
- b : Variables auxiliaires pour modéliser les contraintes sur les utilités triées.

6. Définition de la fonction objectif
- K_values : Une liste de pondérations pour les utilités triées.
- La fonction objectif cherche à maximiser une combinaison pondérée des utilités triées, pondérée par les poids OWA fournis.

7. Affichage des résultats
-   Liste des décisions binaires (1 si le projet est sélectionné, 0 sinon).
- La valeur optimale de la fonction objectif.
-  Les utilités totales des scénarios correspondant à la solution optimale

Question 5:
----------

1. Définition des données et des entrées 
- Nombre de projets (n) : Le problème concerne la sélection de 10 projets (valeur de n = 10).
- Poids OWA (w1 et w2) : L'utilisateur doit fournir deux poids (w1 et w2) qui pondèrent les regrets dans les deux scénarios. La condition est que w2 doit être plus petit que w1.
- Budget total : Le budget total alloué à la sélection des projets est de 100 .
- Matrice des contraintes a :
      - a[0] : Liste des coûts des projets.
      - a[1] et a[2] : Utilités des projets dans les scénarios 1 et 2 respectivement. 
- Valeurs optimales pour les regrets (z_star) : Ce sont les valeurs de référence pour les regrets dans les deux scénarios. Par exemple, z_star[0] et z_star[1] correspondent à la valeur optimale des utilités dans les scénarios 1 et 2 respectivement.

2. Création du modèle d'optimisation avec Gurobi :
- Un modèle Gurobi est créé pour résoudre ce problème d'optimisation.
- Variables binaires b1 : Chaque projet est associé à une variable binaire b1[i]. Si b1[i] = 1, cela signifie que le projet i est sélectionné, sinon il ne l'est pas. Le nombre total de ces variables est égal au nombre de projets (n).
- Variables continues r1 et r2 : Ces variables représentent les regrets dans les deux scénarios. Le regret dans un scénario est défini comme la différence entre la valeur optimale (z_star) et l'utilité des projets sélectionnés dans ce scénario.

3. Contraintes :
- Contrainte sur l'ordre des regrets : La première contrainte assure que r1 >= r2, ce qui impose que le regret du scénario 1 (r1) soit plus grand ou égal au regret du scénario 2 (r2). Cette contrainte impose un ordre sur les regrets.
- Calcul des regrets :
      - Le regret r1 pour le scénario 1 est défini comme la différence entre la valeur optimale z_star[0] et la somme des utilités des projets sélectionnés dans ce scénario, pondérée par les variables binaires b1[i]. 
      - Le regret r2 pour le scénario 2 est défini comme la différence entre la valeur  optimale z_star[0] et la somme des utilités des projets sélectionnés dans ce scénario, pondérée par les variables binaires b1[i]. 
- Contraintes de positivité des regrets : Les regrets doivent être positifs, donc deux contraintes sont ajoutées pour garantir que r1 >= 0 et r2 >= 0.
- Contrainte de budget : La somme des coûts des projets sélectionnés ne doit pas dépasser le budget alloué (100). 

4. Optimisation :
- Le modèle est résolu en minimisant la fonction objectif qui est une combinée des regrets pondérés par les poids w1 et w2. 
- Optimisation : La méthode model.optimize() est appelée pour résoudre le modèle d'optimisation et obtenir les valeurs optimales des variables.

 5. Affichage des résultats :
- Après l'optimisation, le programme affiche la valeur optimale de la fonction objectif, ainsi que les regrets optimaux pour les deux scénarios.
- Les projets sélectionnés sont déterminés en vérifiant les valeurs des variables binaires b1[i] pour chaque projet. Si b1[i].x est proche de 1, cela signifie que le projet i est sélectionné.

Question 6:
----------
Max OWA
1. Importation des outils nécessaires :
- Le programme utilise des bibliothèques pour générer des données aléatoires, mesurer le temps d'exécution et résoudre des problèmes d'optimisation.

2. Paramètres du problème :
- Le programme est configuré pour tester plusieurs tailles de problèmes, définies par le nombre de projets (p_values) et le nombre de scénarios (n_values).

3. Génération des instances :
- Chaque instance comprend des coûts des projets, des utilités des projets par scénario, et un budget. Ces données sont générées aléatoirement.

4. Problème de sac-à-dos Max-OWA :
- Objectif : Maximiser une somme pondérée (OWA) des utilités sur les scénarios, en respectant les contraintes.
- Variables binaires : Indiquent si un projet est sélectionné.
- Contraintes :
     - Budget : Ne pas dépasser la capacité financière.
     - Utilités : Calculées pour chaque scénario.
     - Tri des utilités : Ordre croissant pour respecter l'OWA.
     - Fonction objectif : Maximiser une combinaison pondérée des utilités.

5. Mesure des temps moyens :
- Pour chaque combinaison de tailles de problèmes (n, p), plusieurs instances aléatoires sont résolues. Le temps moyen est calculé et enregistré.

6. Affichage des résultats :
- Le programme affiche le temps moyen de résolution pour chaque combinaison (n, p).



1. Objectif
- Le but est de sélectionner un ensemble de projets sous une contrainte budgétaire tout en minimisant les regrets associés aux différents scénarios. Les regrets sont pondérés selon leur importance (OWA).

2. Étapes principales
(a) Génération d'instances (generate_instance)
Crée des données aléatoires :
- Coûts des projets.
- Utilités des projets pour chaque scénario.
- Budget basé sur 50% de la somme des coûts.

(b) Calcul des valeurs de référence (calculate_z_star)
Pour chaque scénario :
- Résout un problème de maximisation pour déterminer le meilleur résultat possible (utilité maximale).
- Stocke ces résultats comme valeurs de référence z_star.

(c) Résolution principale (sac_a_dos_min_owa)
 Construit et résout un modèle d'optimisation :
- Variables binaires pour indiquer si un projet est sélectionné.
- Calcul des regrets pour chaque scénario (différence entre z_star et les utilités obtenues).
Contraintes pour :
    - Respecter le budget.
    - Garantir un tri décroissant des regrets (nécessaire pour OWA).
- Fonction objectif : minimiser la somme pondérée des regrets (OWA).
- Résolution avec Gurobi.

(d) Mesure des temps moyens (calculate_average_time)
Pour différentes tailles de problèmes :
- Génère plusieurs instances.
- Mesure le temps moyen pour résoudre chaque combinaison de scénarios et projets.

3. Résultats
- Affiche le temps moyen nécessaire pour résoudre chaque taille de problème


Exercice 3:
----------
Question 2:
----------
1. Importation de la bibliothèque Gurobi :
- from gurobipy import * charge la bibliothèque Gurobi, utilisée pour résoudre des problèmes d'optimisation linéaire et combinatoire. Dans ce cas, elle est utilisée pour formuler et résoudre un problème d'optimisation de plus court chemin.

2. Définition du graphe :
- Nœuds : La liste noeuds contient les points du graphe.
- Arcs (arcs) : Le dictionnaire arcs représente les arcs entre ces nœuds et leur coût respectif. Par exemple, l'arc de 'a' à 'b' a un coût de 4, et ainsi de suite pour les autres arcs. 

3. Définition de la source et de la destination :
- source et dest désignent les nœuds de départ et d'arrivée. Dans ce code, la source est le premier nœud ('a'), et la destination est le dernier nœud ('f').

4. Création du modèle d'optimisation :
- model = Model("graphe1_s1") : Crée un modèle d'optimisation. 

5. Définition des variables de décision :
- Variables binaires x_ij : Les variables x[i, j] sont définies comme binaires. Cela signifie que x[i, j] = 1 si l'arc (i, j) est utilisé dans le chemin optimal, et x[i, j] = 0 sinon. Ces variables sont ajoutées au modèle avec la fonction model.addVars().

6. Définition de la fonction objectif :
- Minimisation du coût total : L'objectif est de minimiser le coût total des arcs sélectionnés dans le chemin. Le coût total est calculé comme la somme des coûts des arcs choisis (x[arc] * cost), et on cherche à minimiser cette somme. Cela est réalisé par model.setObjective().

7. Ajout des contraintes de flux :
- Contraintes pour chaque nœud : Le code impose des contraintes pour assurer que le flux de nœuds respectent certaines règles :
     - Flux sortant de la source : Il doit y avoir exactement un arc sortant du nœud source.
     - Flux entrant dans la destination : Il doit y avoir exactement un arc entrant dans le nœud destination.
     - Flux équilibré pour les autres nœuds : Pour les autres nœuds (ceux qui ne sont ni source ni destination), le flux entrant doit être égal au flux sortant. Cela garantit que le chemin est continu.

8. Résolution du modèle :
- model.optimize() : Cette ligne résout le problème d'optimisation en utilisant l'algorithme de Gurobi. Il trouve la solution optimale en termes de minimisation des coûts.

9. Affichage des résultats :
- Si une solution optimale est trouvée, le programme affiche les arcs utilisés dans le chemin optimal et leur coût respectif. Le coût total est également affiché à la fin.
- Si aucune solution optimale n'est trouvée  un message d'erreur est affiché.

**** Ce code peut etre uiliser pour le graphe à gauche pour les deux snéarios 1 et 2 juste en modifiant les couts, et pour le graphe à droite en modifiant le dictionnaire arcs={} et leurs couts.

Question 3:
-----------
** Maxmin:
----------
1. Objectif :
- Le code implémente un problème d'optimisation Maximin à l'aide de Gurobi.Ce problème vise à trouver un chemin optimal dans un graphe orienté reliant une source ('a') à une destination ('f') ou ('g') (graphe de gauche ou de droite respectivement).

2. Représentation des données
- Sommets : Une liste sommets contenant les nœuds du graphe, ici ['a', 'b', 'c', 'd', 'e', 'f'] pour le graphe à gauche ou  ['a', 'b', 'c', 'd', 'e', 'f', 'g'] pour le graphe de droite.
- Arcs et coûts : Les arcs sont modélisés par un dictionnaire arcs, où chaque clé représente un arc (i, j) (de i à j) et la valeur est donnée par (coût_scenario1, coût_scenario2). Cette structure permet de prendre en compte deux scénarios distincts pour chaque arc.

3. Variables de décision
- Variables binaires x_ij : Représentent la sélection des arcs. Si x_ij = 1, l'arc (i, j) est inclus dans le chemin, sinon x_ij = 0.
- Variable continue g : Représente la valeur min-maximisée à travers les deux scénarios de coût.

4. Fonction objectif
- L'objectif est de maximiser g.

5. Contraintes du modèle
- Le problème est soumis à plusieurs contraintes pour garantir la validité du chemin et respecter les coûts dans les deux scénarios.
   a. Conservation du flux : Pour chaque sommet intermédiaire (ni source, ni destination), le nombre d'arcs entrants doit être égal au nombre d'arcs sortants.
   b. Source et destination : - Source 'a' : Un seul arc doit partir de la source.
                                                                  - Destination 'f'  (dans le graphe de gauche) ou 'g' (dans le graphe de droite): Un seul arc doit arriver à la destination.
       c. Contraintes de Maximin : La variable g doit être inférieure ou égale à la somme des coûts pour les arcs sélectionnés, dans chaque scénario.

6. Optimisation
- Une fois le modèle défini, il est résolu avec le solveur Gurobi :model.optimize().

7. Résultats
- Après la résolution, les résultats sont affichés :
            - Valeur de g.
            - Arcs sélectionnés: Les arcs inclus dans le chemin optimal sont identifiés en vérifiant les variables binaires x_ij.

** Maxmin Regret:
-----------------

1.Importation des bibliothèques et données
- gurobipy : Bibliothèque utilisée pour la programmation mathématique et la résolution de problèmes d'optimisation.
- qst2_S2_A_GAUCHE et qst2_S1_A_GAUCHE : Modules importés contenant les valeurs optimales Z1_start et Z2_start pour les scénarios 1 et 2 respectivement.

2. Représentation des données
- arcs : Dictionnaire contenant les arcs du graphe avec leurs coûts associés pour chaque scénario. Par exemple, l'arc (a, b) a un coût de 4 dans le scénario 1 et de 3 dans le scénario 2.
- noeuds : Liste des sommets du graphe, de a (source) à f (destination) ou g (dans le graphe de droite).
- scenarios : Liste indiquant les indices des scénarios disponibles (0 pour le scénario 1, 1 pour le scénario 2).
- ts_opt : Liste contenant les coûts optimaux calculés à l'avance pour chaque scénario (Z1_start et Z2_start).

3. Variables du modèle
- x[i, j] : Variable binaire indiquant si l'arc (i, j) est inclus dans le chemin sélectionné (1 = inclus, 0 = exclu).
- R : Variable continue représentant le regret maximal à minimiser.

4. Fonction objectif
- L'objectif est de minimiser la variable R, c'est-à-dire le regret maximal parmi tous les scénarios.

5. Contraintes
- Regret maximal pour chaque scénario : Pour chaque scénario s, la contrainte garantit que le regret maximal R est supérieur ou égal à la différence entre:
                     - Σ arcs[i, j][s] * x[i, j] : Le coût total du chemin sélectionné dans le scénario s.
         - ts_opt[s] : Le coût optimal du scénario s.
- Contraintes de connectivité:
         - Contrainte de départ (source) : Assure qu'un et un seul arc part du sommet source (a).
                     - Contrainte d'arrivée (destination) : Assure qu'un et un seul arc arrive au sommet destination (f) ou (g).
                    - Conservation du flux : Assure que, pour chaque nœud intermédiaire (ni source, ni destination), le nombre d'arcs entrant est égal au nombre d'arcs sortant (conservation du flux).

6. Résolution et analyse des résultats
- Résolution du modèle "model.optimize()" :Résout le modèle pour trouver la solution optimale.
- Parcours des arcs sélectionnés : la boucle for parcourt les arcs pour identifier ceux qui font partie du chemin sélectionné.
- Calcul des coûts totaux pour chaque scénario : Cumul des coûts des arcs sélectionnés pour les scénarios 1 et 2.
- Calcul des regrets pour chaque scénario :Différence entre le coût total du chemin sélectionné et le coût optimal pour chaque scénario.
- Affichage des résultats : Affiche la valeur minimale du regret maximal.

** Max OWA:
-----------
1. Modélisation et Fonction Objectif
Objectif : Maximiser une agrégation pondérée des coûts triés des deux scénarios.
Cela se fait avec la méthode OWA (Ordered Weighted Averaging), où les poids donnés à chaque scénario sont définis par weights = [k, 1] pour chaque valeur de 
𝑘 testée (2, 4, 8, 16).

2. Variables
- 𝑥[𝑖,𝑗] : Variable binaire indiquant si l'arc (𝑖,𝑗) est sélectionné dans la solution.
- 𝑡𝑠[𝑠] : Variable continue représentant le coût total des arcs sélectionnés dans le scénario 𝑠.
- 𝑧[𝑠] : Valeur triée des coûts totaux (𝑧[0] est la plus petite, 𝑧[1] est la plus grande).

3. Contraintes
- Connectivité :
Chaque sommet (excepté le départ et l'arrivée) doit respecter l'équilibre entre les arcs entrants et sortants, garantissant ainsi un chemin valide.
- Calcul des coûts :
Les variables 𝑡𝑠[𝑠] calculent le coût total dans chaque scénario, en fonction des arcs sélectionnés.
- Tri des coûts :
Les variables 𝑧[0] et 𝑧[1] doivent respecter l'ordre croissant des coûts des deux scénarios (𝑧[0]≤𝑧[1]).

4. Résolution pour différentes valeurs de 𝑘
- Le modèle est résolu pour chaque valeur de 𝑘 (2, 4, 8, 16), modifiant ainsi les pondérations dans la fonction objectif.
- Les résultats incluent la valeur de la fonction objectif et les arcs sélectionnés.

** Min OWA:
----------

1. Données du problème
- Arcs : Le graphe est défini par un ensemble d'arcs, chaque arc ayant des coûts associés pour deux scénarios différents. 
- Sommets : Liste des sommets du graphe.
- Paramètres k : Plusieurs valeurs de k sont testées, qui influencent la pondération dans le calcul de la fonction objectif.
- Coûts optimaux (ts_opt) : Les coûts optimaux pour les deux scénarios sont donnés et utilisés pour calculer les regrets.

2. Modélisation avec Gurobi
2.1 Variables de décision
- x[arc] : Variable binaire indiquant si un arc est sélectionné dans la solution ou non.
- ts[s] : Coût total du chemin sélectionné pour le scénario s.
- regrets[s] : Différence entre le coût total du scénario et son coût optimal (le regret).
- z : Regrets triés en ordre décroissant, utilisés dans la fonction objectif.

2.2 Fonction objectif
- Le but est de minimiser une combinaison pondérée des regrets triés, avec des poids déterminés par la valeur de k.
- La fonction objectif est donnée par :
Minimiser 𝑘⋅𝑧[0]+1⋅𝑧[1]où 𝑧[0] et 𝑧[1] sont les regrets triés par ordre décroissant.

3. Contraintes
3.1 Contraintes de connectivité
- Chaque sommet intermédiaire doit respecter la règle :
                   Flux entrant=Flux sortant
Cela garantit que le chemin est valide et traverse uniquement les sommets intermédiaires.
3.2 Calcul des coûts totaux
- Pour chaque scénario, le coût total est calculé comme la somme des coûts des arcs sélectionnés.
3.3 Calcul des regrets
- Le regret pour un scénario est la différence entre le coût total calculé et le coût optimal donné.
3.4 Tri des regrets
- Une contrainte impose que 𝑧[0]≥𝑧[1], assurant que les regrets sont triés en ordre décroissant.
- De plus, chaque regret trié 𝑧[𝑠] doit être supérieur ou égal au regret correspondant.

4. Résolution pour différentes valeurs de k
- Pour chaque valeur de k, le modèle est résolu, et les résultats (valeur de la fonction objectif, arcs sélectionnés, regrets, etc.) sont enregistrés.
- Si le modèle n’a pas de solution optimale, les résultats pour cette valeur de k restent vides.

5. Affichage des résultats
- Les résultats incluent :
        - La valeur de la fonction objectif.
        - La liste des arcs sélectionnés dans le chemin optimal.
        - Les regrets calculés et triés pour les deux scénarios.
        - La combinaison pondérée des regrets, selon les poids définis par 𝑘.


Question 4:
----------
Max OWA:
-------

1. Génération d'un graphe aléatoire
- La fonction generate_random_graph(p, n) crée un graphe orienté avec :
    - p nœuds (nommés n0, n1, etc.),
    - un nombre d'arcs choisi aléatoirement entre 30 % et 50 % du nombre maximal d'arcs possible pour un graphe complet,
    - des coûts aléatoires associés à chaque arc pour n scénarios.
Le graphe est représenté par une liste de nœuds et un dictionnaire d'arcs, où chaque arc est associé à une liste de coûts (un coût pour chaque scénario).

2. Modélisation et résolution du problème Max OWA
La fonction solve_max_owa(nodes, arcs, n) utilise Gurobi pour modéliser et résoudre le problème. Voici les étapes principales de cette modélisation :

a) Variables du modèle :
- x : Variables binaires pour indiquer si un arc est sélectionné (1) ou non (0).
ts : Coût total du chemin sélectionné pour chaque scénario.
- z : Coûts triés dans un ordre croissant pour chaque scénario.
b) Fonction objectif :
- Maximiser la somme pondérée des coûts triés (z).
c) Contraintes principales :
- Connectivité : Le chemin sélectionné doit être valide, c'est-à-dire qu'il doit respecter les flux entrants/sortants sauf pour le nœud source et le nœud destination.
- Calcul des coûts (ts) : Pour chaque scénario, le coût total correspond à la somme des coûts des arcs sélectionnés.
- Ordre croissant des valeurs (z) : Les valeurs dans z doivent être inférieures ou égales aux coûts correspondants et triées en ordre croissant.
d) Résolution :
- Le modèle est optimisé à l'aide du solveur Gurobi. Si une solution optimale est trouvée, les arcs sélectionnés et la valeur optimale de l'objectif sont renvoyés.

3. Simulation sur plusieurs configurations
- Le programme exécute une série de simulations pour différentes combinaisons de :
    - n (nombre de scénarios),
    - p (nombre de nœuds).
- Pour chaque combinaison, il génère 10 graphes aléatoires, les résout, et mesure le temps de résolution moyen. Les résultats sont ensuite stockés et affichés.

4. Résultats
- À la fin, les temps moyens de résolution sont imprimés pour chaque combinaison (n, p), permettant d'analyser l'impact de la taille du graphe (nombre de nœuds et de scénarios) sur la complexité et le temps de résolution.























