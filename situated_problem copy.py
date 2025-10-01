# 1. Leer y limpiar archivo
with open("M-gene.txt") as f:
    lineas = f.read().splitlines()

# Quitar primera línea y unir el resto en un string continuo
gene = "".join(lineas[1:]).strip()  # eliminamos espacios o \r residuales

# 2. Transformar la cadena para Manacher
# Se usa el delimitador '#' entre caracteres y '^' y '$' en los extremos
text = "^" + "#".join(gene) + "#$"

# 3. Inicializar variables
n = len(text)
P = [0] * n
center = 0
right = 0

# 4. Algoritmo de Manacher
for i in range(1, n - 1):
    mirror = 2 * center - i
    if i < right:
        P[i] = min(right - i, P[mirror])
    
    # Expandir alrededor de i
    while text[i + P[i] + 1] == text[i - P[i] - 1]:
        P[i] += 1
    
    # Actualizar center y right
    if i + P[i] > right:
        center = i
        right = i + P[i]

# 5. Encontrar el palíndromo más largo
max_len = max(P)
center_index = P.index(max_len)
start = (center_index - max_len) // 2  # índice en la cadena original
longest_palindrome = gene[start: start + max_len]

# 6. Resultados
print("Longest palindrome length:", max_len)
print("Start index:", start)
print("Longest palindrome sequence:", longest_palindrome)
