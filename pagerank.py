import numpy as np
import matplotlib.pyplot as plt
import networkx as nx

paginas = ["A", "B", "C", "D"]
enlaces = {0: [1, 2], 1: [2], 2: [0], 3: [2]}
n = len(paginas)


def construir_M(enlaces, n):
    """Matriz de enlaces: M[destino, origen] = 1 / (enlaces salientes del origen)."""
    M = np.zeros((n, n))
    for origen, destinos in enlaces.items():
        for destino in destinos:
            M[destino, origen] = 1 / len(destinos)
    return M


def matriz_google(M, d=0.85):
    """G = d*M + (1-d)/n * J, con J = matriz de unos."""
    n = M.shape[0]
    return d * M + (1 - d) / n * np.ones((n, n))


def metodo_potencia(G, tol=1e-8, max_iter=200):
    """Multiplica G por r repetidamente hasta que r deja de cambiar."""
    n = G.shape[0]
    r = np.ones(n) / n  
    for i in range(1, max_iter + 1):
        r_nuevo = G @ r
        if np.linalg.norm(r_nuevo - r, 1) < tol:
            return r_nuevo, i
        r = r_nuevo
    return r, max_iter


def pagerank_eig(G):
    """Vector propio asociado al valor propio 1, normalizado para sumar 1."""
    valores, vectores = np.linalg.eig(G)
    v = np.real(vectores[:, np.argmax(np.real(valores))])
    return v / v.sum()


d = 0.85
M = construir_M(enlaces, n)
G = matriz_google(M, d)

print("Matriz de enlaces M:")
print(M)
print("\nSuma de cada columna de M:", M.sum(axis=0))
print("\nMatriz de Google G (d = 0.85):")
print(np.round(G, 4))

r, iteraciones = metodo_potencia(G)
v = pagerank_eig(G)

print(f"\nEl método de la potencia convergió en {iteraciones} iteraciones")
print("\nPágina | Potencia | Vector propio")
for p, a, b in sorted(zip(paginas, r, v), key=lambda x: -x[1]):
    print(f"   {p}   |  {a:.4f}  |    {b:.4f}")

print("\nRanking final:", " > ".join(p for p, _ in sorted(zip(paginas, r), key=lambda x: -x[1])))

print("\nEfecto de d en el PageRank:")
print("   d   |    A     B     C     D")
resultados_d = {}
for dd in [0.5, 0.85, 0.99]:
    rr, _ = metodo_potencia(matriz_google(M, dd))
    resultados_d[dd] = rr
    print(f" {dd:.2f}  | " + "  ".join(f"{x:.3f}" for x in rr))


grafo = nx.DiGraph()
grafo.add_nodes_from(paginas)
for origen, destinos in enlaces.items():
    for destino in destinos:
        grafo.add_edge(paginas[origen], paginas[destino])

posiciones = {"A": (0, 0), "B": (1, 1), "C": (2, 0), "D": (1, -1)}
tamanos = [r[i] * 9000 for i in range(n)]

fig, ejes = plt.subplots(1, 2, figsize=(12, 5))


nx.draw_networkx(
    grafo, posiciones, ax=ejes[0], node_size=tamanos, node_color="#F5A524",
    font_weight="bold", font_size=14, arrowsize=25, width=2,
    connectionstyle="arc3,rad=0.15",
)
for i, p in enumerate(paginas):
    x, y = posiciones[p]
    ejes[0].text(x, y - 0.32, f"{r[i]:.3f}", ha="center", fontsize=11)
ejes[0].set_title("Red de páginas (tamaño = PageRank)")
ejes[0].axis("off")
ejes[0].margins(0.2)

ancho = 0.25
for k, (dd, rr) in enumerate(resultados_d.items()):
    ejes[1].bar(np.arange(n) + k * ancho, rr, ancho, label=f"d = {dd}")
ejes[1].set_xticks(np.arange(n) + ancho)
ejes[1].set_xticklabels(paginas)
ejes[1].set_ylabel("PageRank")
ejes[1].set_title("Efecto del factor d")
ejes[1].legend()

plt.tight_layout()
plt.savefig("pagerank_resultado.png", dpi=150)
plt.show()