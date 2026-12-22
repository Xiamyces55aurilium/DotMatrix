import matplotlib.pyplot as plt

# 1. Sequences
seq1 = "ACGTA"
seq2 = "ACGTC"

# 2. Settings (new)
window = 3
stringency = 2

# 3. Empty matrix (same as before)
matrix = [[0] * len(seq1) for _ in range(len(seq2))]

# 4. Fill the matrix (this REPLACES the old two-loop version)
for i in range(len(seq2) - window + 1):
    for j in range(len(seq1) - window + 1):
        matches = 0
        for k in range(window):
            if seq2[i + k] == seq1[j + k]:
                matches += 1
        if matches >= stringency:
            matrix[i][j] = 1

# 5. Print as text (same as before)
for row in matrix:
    print(row)

# 6. Draw it (same as Lesson 2)
plt.imshow(matrix, cmap="Greys")
plt.xticks(range(len(seq1)), list(seq1))
plt.yticks(range(len(seq2)), list(seq2))
plt.xlabel("Sequence 1")
plt.ylabel("Sequence 2")
plt.title("Dot plot")
plt.show()
