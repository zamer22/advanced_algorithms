with open("M-gene.txt") as file:
    gene = file.read()

gene = gene.splitlines()
gene = gene[1:]
gene = "\n".join(gene)
gene =gene.replace("\n", "")


text = gene

text = list(text)
n = len(text)
e = 2 * n + 3
P = [0] * e

center = limit = 0

for i in range(0, len(text) * 2 + 1):
    if i % 2 == 0:
        text.insert(i, "$")
text.insert(0, "@")
text.append("#")


for i in range(1, e - 1):
    if i < limit:
        symmetrical = 2 * center - i
        
        P[i] = min(limit - i, P[symmetrical])
    
    gap = P[i] + 1
    while text[i - gap] == text[i + gap]:
        P[i] += 1
        gap += 1
    
    if (i + P[i]) > limit:
        limit = i + P[i]
        center = i

print(center)
start = (center - P[center] - 1) / 2
start = int(start)

print(P[center])
print(start)
print(len(gene))


for i in range(start, start + P[center]):
    print(gene[i], end = "")

