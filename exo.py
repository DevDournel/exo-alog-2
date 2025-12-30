# =========================
# PROBLÈME 1
# Somme des éléments distincts de deux tableaux
# =========================

A = [3, 1, 7, 9]
B = [2, 4, 1, 9, 3]

somme = 0

# Éléments de A non présents dans B
for i in range(len(A)):
    trouve = False
    for j in range(len(B)):
        if A[i] == B[j]:
            trouve = True
    if not trouve:
        somme += A[i]

# Éléments de B non présents dans A
for i in range(len(B)):
    trouve = False
    for j in range(len(A)):
        if B[i] == A[j]:
            trouve = True
    if not trouve:
        somme += B[i]

print("Somme des éléments distincts :", somme)


# =========================
# PROBLÈME 2
# Produit scalaire et orthogonalité
# =========================

# Procédure dot_product
def dot_product(v1, v2):
    ps = 0
    for i in range(len(v1)):
        ps += v1[i] * v2[i]
    return ps


# Algorithme principal
n = int(input("\nEntrez la dimension des vecteurs : "))
k = int(input("Entrez le nombre de couples de vecteurs : "))

for _ in range(k):
    print("\nEntrez les éléments du vecteur v1 :")
    v1 = list(map(float, input().split()))

    print("Entrez les éléments du vecteur v2 :")
    v2 = list(map(float, input().split()))

    ps = dot_product(v1, v2)

    if ps == 0:
        print("Les vecteurs sont orthogonaux")
    else:
        print("Les vecteurs ne sont pas orthogonaux")
