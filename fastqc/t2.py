import sys
import pandas as pd
from collections import Counter

# 从命令行取第一个参数作为 CSV 文件名
if len(sys.argv) < 2:
    print("用法: python script.py <csv文件名>")
    sys.exit(1)

csv_file = sys.argv[1]

df = pd.read_csv(csv_file)
counter = Counter()

for x in df["geneID"].dropna():
    counter.update(x.split("/"))

print("Unique genes:", len(counter))
for gene, n in counter.most_common():
    print(gene, n)
