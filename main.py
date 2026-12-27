from Bio import SeqIO
import matplotlib.pyplot as plt
from dotplot import dot_matrix

record1 = SeqIO.read("data/seq1.fasta", "fasta")
record2 = SeqIO.read("data/seq2.fasta", "fasta")
seq1 = str(record1.seq).upper()
seq2 = str(record2.seq).upper()

matrix = dot_matrix(seq1, seq2, window=10, stringency=8)

plt.imshow(matrix, cmap="Greys", interpolation="nearest")
plt.xlabel(record1.id)
plt.ylabel(record2.id)
plt.savefig("dotplot.png")
plt.show()