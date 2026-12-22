# Erdős 217 · El orden de los puntos

**Frank Luis Villarreal Villón** · 21 de diciembre de 2026 · Resultado parcial para revisión

[Aplicación interactiva](https://franhzjo.github.io/problem-erdos/217/) · [Lema 1, ejemplo y variación](CLIQUE.md) · [Nueva cota](TERMINALS.md) · [Argumento inicial](PROOF.md) · [Bitácora](RESEARCH.md) · [Problema](https://erdosproblemaday.com/problem/217)

Para cada punto de una lista, mira las distancias a sus vecinos de la derecha, desde el más cercano en la lista hasta el último. Repite hacia la izquierda. Queremos que ambas listas crezcan estrictamente. Podemos ignorar pares de puntos, manteniendo todos los puntos y comparando también las entradas que queden separadas por huecos.

Si hay a lo sumo n − 1 distancias distintas y los puntos están en posición general, el número R de pares ignorados satisface **n ≤ 20√R + 3 para n ≥ 5**. Se cumple para todo orden. La demostración no depende de los programas. Esta condición necesaria deja abierta la existencia de configuraciones de diez o más puntos.

**Revisión del 22 de diciembre.** El [ejemplo de ocho transiciones](shift_example.py) usa nueve puntos y comprueba diez fallos de 28. Ilustra únicamente el lema del grafo. La cota original 41√R + 13 se reduce a 24√R + 10 mediante un ancla y a 20√R + 3 para n ≥ 5 usando las últimas entradas retenidas. Se comparan las dos notas de diciembre de Yi Yu en [CLIQUE.md](CLIQUE.md).

## English abstract

For any ordering of n points in the plane with no three collinear, no four concyclic and at most n−1 distinct distances, deleting R unordered pairs to make the retained distances strictly increasing outwards on each side of each vertex requires n ≤ 20√R + 3 for n ≥ 5. The proof counts failures of a one-step distance-preserving shift and bounds rank variation across holes. This gives a quadratic deletion obstruction for every hypothetical large planar crescent. It does not classify all possible sizes.

## Reproduction

Open index.html in a modern browser. To test the examples, run the following in this directory using Python 3.11+ and Node.js 18+. No packages or network access are required.

~~~sh
python check.py
python shift_example.py
node test.cjs
~~~

The three examples have exact minima 0, 2 and 4 respectively, for those specific figures. For the five-point example the listed y-coordinates are multiplied by √3. Python checks noncollinearity, nonconcyclicity and the multiplicities with integer arithmetic. It tests all orders and rules out each deletion set one below the claimed minimum when positive. Smaller deletion sets could be enlarged, so this suffices. A branching algorithm exhibits a matching upper bound. The JavaScript test validates the displayed deletions by scanning both sides of every point in all 864 orders.

OpenAI Codex developed the research, text and software at the submitter's request. Separate instances of the same model reviewed the argument. No human peer review, priority or formal verification is claimed.
