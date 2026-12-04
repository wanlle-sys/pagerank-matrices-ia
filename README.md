# PageRank con operaciones matriciales

Proyecto de investigación: **Aplicación de las operaciones matriciales en Inteligencia Artificial**.

Este programa calcula el PageRank (el algoritmo original de Google) de una red de 4 páginas usando matrices con NumPy.

## ¿Qué hace?

1. Construye la **matriz de enlaces M** a partir del grafo de páginas.
2. Construye la **matriz de Google** `G = d·M + (1−d)/n · J`, con `d = 0.85`.
3. Calcula el ranking con el **método de la potencia** (`r = G · r`).
4. Verifica el resultado con **valores y vectores propios** (`np.linalg.eig`).
5. Compara el efecto del factor `d` (0.5, 0.85 y 0.99).
6. Dibuja el grafo y las barras de comparación.

## Red de ejemplo

```
A → B, C
B → C
C → A
D → C
```

## Resultados (d = 0.85)

| Página | PageRank |
|--------|----------|
| C | 0.3941 |
| A | 0.3725 |
| B | 0.1958 |
| D | 0.0375 |

Ranking final: **C > A > B > D**. El método de la potencia converge en 37 iteraciones y coincide con el cálculo por vectores propios.

![Resultado](pagerank_resultado.png)

## Cómo ejecutarlo

1. Instala Python desde [python.org](https://www.python.org/downloads/).
2. Instala las librerías:
   ```
   pip install numpy matplotlib networkx
   ```
3. Ejecuta el programa:
   ```
   python pagerank.py
   ```
   (En Windows también puedes usar `py pagerank.py`).

## Video explicativo

[Enlace al video en YouTube](PEGA_AQUI_EL_ENLACE)

## Autor

[Tu nombre] · [Asignatura] · [Fecha]
