seq1 = "ACGTA"
seq2 = "ACGTC"

matrix = [[0]*len(seq1) for _ in range(len(seq2))]

for i in range(len(seq2)):
    for j in range(len(seq1)):
        if seq2[i] == seq1[j]:
            matrix[i][j] = 1
        else:
            matrix[i][j] = 0
for row in matrix:
    print(row)
import matplotlib.pyplot as plt
plt.xticks(range(len(seq1)), list(seq1))
plt.yticks(range(len(seq2)), list(seq2))
plt.xlabel("Sequence 1")
plt.ylabel("Sequence 2")
plt.title("Dot Plot")
plt.imshow(matrix,cmap="Greys")
plt.show
