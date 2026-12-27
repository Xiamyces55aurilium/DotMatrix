def dot_matrix(seq1, seq2, window, stringency):
    matrix = [[0] * len(seq1) for _ in range(len(seq2))]
    for i in range(len(seq2) - window + 1):
        for j in range(len(seq1) - window + 1):
            matches = 0
            for k in range(window):
                if seq2[i + k] == seq1[j + k]:
                    matches += 1
            if matches >= stringency:
                matrix[i][j] = 1
    return matrix