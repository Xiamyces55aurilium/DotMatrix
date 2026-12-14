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
