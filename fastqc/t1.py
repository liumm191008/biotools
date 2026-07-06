import pandas as pd
from collections import Counter

df = pd.read_csv("test.cluster3_Reactome.csv")

counter = Counter()

for gene_ids in df["geneID"].dropna():
    counter.update(gene_ids.split("/"))

print("Unique genes:", len(counter))
print("\nTop genes appearing in Reactome pathways:")

for gene, count in counter.most_common(20):
    print(f"{gene}\t{count}")
