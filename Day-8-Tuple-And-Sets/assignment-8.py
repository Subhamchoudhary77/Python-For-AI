# Given two sets, check whether Set A is a subset of Set B.
A = {10, 20, 30}
B = {10, 20, 30, 40, 50, 60}

# Find disjoint sets: Two sets are disjoint if they have no common elements.
C = {10, 20, 30}
D = {40, 50, 60}
E = {20, 30, 40}


# 1. Check whether A is a subset of B.
print(A.issubset(B))

# 2. Check whether B is a subset of A.
print(B.issubset(A))

# 3. Check whether A is a superset of B.
print(A.issuperset(B))

# 4. Check whether C and D are disjoint.
print(C.isdisjoint(D))
# 5. Check whether C and E are disjoint.
print(C.isdisjoint(E))

# 6. Print a meaningful message for each result.
print(f"C and D are Disjoint while C and E and not disjoint")