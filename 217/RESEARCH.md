# Investigación 217 · Frank Luis Villarreal Villón

## Revisión del 22 de diciembre de 2026

La fórmula de partida 3N²/16 − 2N vale −4 para N = 8. Se conservan las estimaciones de clique antes de simplificar, que exigen al menos ocho comparaciones fallidas. [Lema 1](CLIQUE.md) exhibe diez fallos con una reflexión deslizante y compara los resúmenes de Yi Yu en [Zenodo 24732329](https://doi.org/10.5281/zenodo.24732329) y [24755243](https://doi.org/10.5281/zenodo.24755243). El control shift_example.py corrigió dos distancias transcritas y verifica también los 210 determinantes.

Se evita cobrar dos veces los huecos iniciales. Descartar primero los puntos con demasiados huecos mejora la prueba anclada hasta 24√R + 10. Durante las revisiones adversariales surgió otra prueba. En lugar de un ancla común se elige una entrada terminal por fila y se promedian las últimas entradas en las filas excepcionales. Así se obtiene [n ≤ 20√R + 3](TERMINALS.md) para n ≥ 5. Ambas pruebas se basan en desigualdades, sin extrapolar el cálculo de ejemplos.

**Siguiente paso.** Explorar si la multiplicidad 1,…,n−1 impone un orden con pocas eliminaciones. Las cotas inferiores universales no garantizan ese orden.

21 de diciembre de 2026 · Resultado parcial. El [catálogo](https://erdosproblemaday.com/problem/217) y la [base comunitaria](https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml) lo registran abierto. Se eligió por la posibilidad de separar la prueba geométrica de los experimentos.

## Pregunta completa

¿Para qué enteros positivos n existen n puntos del plano, sin tres alineados ni cuatro concíclicos, con n−1 distancias distintas cuyas multiplicidades son 1 hasta n−1 en algún orden? El orden de los puntos de nuestro experimento es una variable adicional, independiente del orden de las multiplicidades.

## Antecedentes

- [Burt et al., Crescent Configurations](https://doi.org/10.5281/zenodo.10606286).
- [Wang, 2026](https://arxiv.org/abs/2611.03688), exclusión para nueve puntos. La propiedad no se hereda automáticamente al quitar un punto.
- [Resumen de MathWorld](https://mathworld.wolfram.com/CrescentConfiguration.html) y [trabajo de Branch](https://github.com/oakplank/mathematics/tree/64a2464dafd0907e693b95591a66bc6cbe6aa525/erdos/217) sobre restricciones para diez.
- [Yi Yu, 2612.01054](https://aixiv.online/abs/2612.01054) y [2612.01557](https://aixiv.online/abs/2612.01557). Se consultaron los resúmenes del caso de orden exacto. No se reivindica prioridad.

## Intentos y corrección

La primera vía consistía en descartar el orden estrictamente creciente sin excepciones. Los trabajos de Yu ya tratan ese caso y dan una cota de distancias más fuerte. Se cambió la pregunta auxiliar para permitir borrar pares en cualquier lugar y exigir crecimiento solo en las entradas conservadas. El grafo de desplazamientos de la sección 1 de PROOF.md proporciona una obstrucción geométrica sin hipótesis sobre el orden.

La primera revisión adversarial detectó una inferencia incorrecta. El rango menos la longitud del intervalo sí puede bajar si se salta una entrada borrada. La sección 3 carga la variación descendente al número de huecos. La pérdida total pasa de 6R a 8R. La constante 41 sigue siendo válida. Una segunda instancia separada examinó la prueba corregida y confirmó el recuento de no aristas, la estimación de rangos, la variación y la desigualdad final sin objeciones abiertas. Se comprobó también la codificación UTF-8. Ambas revisiones fueron de IA.

## Evidencia y bloqueo

Los ejemplos de cuatro, cinco y seis puntos tienen mínimos de 0, 2 y 4 borrados al recorrer 24, 120 y 720 órdenes. Las salidas están en results.txt. Las pruebas por programa ilustran el teorema. La demostración general es analítica.

Para cerrar el problema por esta vía faltaría que las multiplicidades obligaran a admitir algún orden con pocas excepciones, o una contradicción geométrica independiente del orden. El ejemplo de seis puntos ya requiere cuatro borrados, por lo que suponer que siempre existe un orden perfecto es falso. La cota cuadrática mejora la exclusión de cero borrados, pero es débil para tamaños pequeños. Siguiente paso concreto, modelar las clases de distancias de multiplicidad alta como grafos y estudiar cuántos conflictos de orden pueden evitarse conjuntamente en esos grafos, empezando con diez puntos. No se supone que el caso de diez implique automáticamente los mayores.
