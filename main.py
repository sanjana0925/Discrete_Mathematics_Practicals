
A = {"win", "free", "offer", "prize", "money", "claim"}
B = {"win", "free", "discount", "offer", "sale"}

common = A.intersection(B)
unique = A.union(B)

similarity = len(common) / len(unique)

print("Set A:", A)
print("Set B:", B)
print("Common Words:", common)
print("Unique Words:", unique)
print("Jaccard Similarity:", similarity)

if similarity >= 0.5:
    print("Classification: SPAM")
else:
    print("Classification: NOT SPAM")