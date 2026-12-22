# Problemas-erdos · 322

## Revisión del 22 de diciembre de 2026 · Frank Luis Villarreal Villón

Se derivó una [segunda prueba de grado cinco](RESULTANT.md) desde los coeficientes principales. Intentar obtener directamente una potencia del parámetro B por combinaciones lineales no fue concluyente en el caso B. Dividir primero por b y usar r = B/b, tratando b = 0 aparte, deja dos determinantes de tamaños 4 y 11. El programa resultant.py certifica las identidades en 9 y 42 enteros distintos. Una revisión adversarial calculó de nuevo ambas resultantes por eliminación gaussiana y comprobó los casos especiales. La prueba en el primo 7 se conserva como ruta alternativa.

Se contrastaron los parámetros k = 3, d = 12 en la sección 3 y el lema 4.1 de [Davidson y Wooley](https://hexagonmath.org/pdf/2612.01182v2). El conteo en direcciones fijas es incondicional. La deducción uniforme sobre todas las direcciones requiere el insumo (7). El ejemplo de Mahler y la búsqueda hasta dos millones no establecen esa uniformidad.

**Siguiente paso.** Clasificar la rama de grado seis con suma intermedia cúbica y buscar una alternativa incondicional a (7). La revisión de la conjetura anunciada de Bombieri–Lang queda fuera del trabajo.

**21 de diciembre de 2026.** Bitácora del proyecto. La nota propone un resultado parcial para revisión. El argumento global se presenta como implicación condicional.

## Entrega y reproducción

El formulario de Erdős Problem a Day ha confirmado la recepción de la contribución como resultado parcial. En el envío se incluyeron la dependencia de Bombieri–Lang, el argumento de grado cinco, las referencias y el papel de las herramientas de IA. El acuse no acredita la corrección de la prueba.

La [versión pública de los manuscritos y programas](https://github.com/franhzjo/problem-erdos/commit/c7c2b07e7f40cd8c9279c5d6c584124f0f07c164) incluye las salidas de los dos programas Python. La aplicación interactiva amplía la explicación del conteo, la identidad y la parte condicional. La comprobación con **node test_app.cjs** contrastó el buscador de la app con una enumeración directa de ternas ordenadas hasta 10 000 y reprodujo el primer máximo de 36. También se probaron las cinco escalas de la tabla, los parámetros de Mahler para todas las raíces de 1 a 10 000 y las 2646 comprobaciones polinómicas módulo 7.

## Enunciado que se estudia

Para cada entero fijo $k\ge3$, sea $r_k(n)$ el número de tuplas **ordenadas de enteros positivos** tales que $x_1^k+\cdots+x_k^k=n$. Se pregunta por el orden de crecimiento y si para todo $k$ existe $c_k>0$ con $r_k(n)>n^{c_k}$ para infinitos $n$. Distinguimos el máximo $M_k(X)=\max_{1\le n\le X}r_k(n)$ del conteo en un entero particular. El exponente que aparece en la pregunta no puede depender de $n$.

- Se consultaron [el catálogo](https://erdosproblemaday.com/problem/322), [la base de teorth](https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml) y [la formalización](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/322.lean). El acceso directo a la página de Bloom estuvo bloqueado para la búsqueda. La formalización enuncia la pregunta universal. El catálogo también incluye la del crecimiento.
- [341](https://erdosproblemaday.com/problem/341) ya tiene contraejemplo formal y [373](https://erdosproblemaday.com/problem/373) tiene una resolución formal anunciada. Se eligió únicamente el 322.
- Aunque la base consultada muestra el 322 abierto, [Kuosa, pp. 1–2](https://hexagonmath.org/2612.02499v1) da una cota subpolinómica para $k\ge4$ con $k+1$ primo y cita la [refutación formal de Sam para cuatro potencias](https://conjectures.io/results/fb5a0508-d2f1-4611-a899-306847407acd). La nota de este proyecto no reclama esa refutación. Se centra en la pregunta más fina de crecimiento para cubos.

## Antecedentes y dependencia matemática

1. [Erdős, 1936](https://www.renyi.hu/~p_erdos/1936-09.pdf) da una cota de escala $\exp(c_k\log n/\log\log n)$ en una subsucesión, con ceros permitidos. [Mahler, 1936](https://carmamaths.org/resources/mahler/docs/040.pdf) aporta la identidad que da el exponente inferior $1/12$ para cubos. [Bloom](https://www.thomasbloom.org/notes/hypothesisk.html) explica cómo descubrirla.
2. [Mordell, 1942](https://doi.org/10.1112/jlms/s1-17.3.139) estudia identidades de grado hasta cuatro. La sección 3 vuelve a deducir la clasificación necesaria con positividad. [Erdős y Szemerédi, 1973, p. 83, (4)](https://www.renyi.hu/~p_erdos/1973-17.pdf) plantean la posible cota superior $O(n^{1/12})$.
3. [Davidson y Wooley, lema 4.1](https://hexagonmath.org/pdf/2612.01182v2) deducen de Bombieri–Lang débil una cota fuera de una hipersuperficie fija. Se emplea exclusivamente ese lema para $k=3$, $d=12$. El [informe del MIT](https://math.mit.edu/~drew/vojta/) distingue comprobar en Lean los enunciados formalizados de verificar su correspondencia con el manuscrito. No se auditó por cuenta propia ese insumo.
4. Las búsquedas por Mahler, Mordell, las sumas de tres cubos, la hipótesis K y la pregunta de 1973 no localizaron la misma fórmula asintótica con constante y término de error. Esta búsqueda es incompleta por naturaleza y no establece prioridad.

## Desarrollo y cambios de estrategia

- El método clásico de subconjuntos de primos produce una ganancia subpolinómica, porque el tamaño del producto de primos introduce el factor $\log\log n$. Ajustar el reparto de divisores no elimina por sí solo esa pérdida.
- Las identidades polinómicas reales con suma constante de potencias pares son constantes por los coeficientes líderes. La extensión directa de Mahler a cuartas potencias falla.
- Para $k=4$ se exploró el descenso a superficies y curvas, con una comprobación de la obstrucción geométrica sobre la cuártica de Fermat. La reducción módulo 5 en $\mathbb Q_5(\sqrt5)$ excluye puntos de esa cuártica aunque toda cónica lisa sobre $\mathbb Q_5$ tiene puntos allí. Se descartó como vía de originalidad al localizar el resultado de Kuosa y la referencia a Sam. No interviene en la prueba de los cubos.
- En $k=3$ sustituimos el polinomio excepcional por una componente homogénea mediante un número fijo de dilataciones. Sus direcciones forman curvas planas fijas. Normalizar las curvas racionales separa las formas binarias con dos raíces distintas de las potencias puras. La suma de indicadores de Euler sobre divisores elimina una pérdida en el término de error.
- Los grados hasta cuatro dejan únicamente la familia positiva de Mahler. Al contar todos sus parámetros racionales admisibles y descartar coincidencias mediante la valoración en 3, se obtiene el término principal exacto.

## Revisión adversarial y pruebas

Revisión por instancias distintas de OpenAI Codex (GPT-6), sin comunicarles un veredicto previo. La revisión detectó una normalización incorrecta en un primer cálculo. Con $s=x+y$ en el nivel 1, la primera entrada debe ser $s^4/9$. Usar $s^4/3$ con escala 3 y $s=1$ habría dado $(1,2,2)$, cuya suma de cubos es 17 y no 27. Se corrigieron la condición de divisibilidad, la constante máxima y la progresión que la alcanza. La comprobación queda en el código.

Se revisaron la uniformidad en el nivel, la disyunción de permutaciones, los casos de género positivo, el argumento de ideales y unidades, la eliminación de coeficientes y la constante. Se incorporó la atribución a Mordell. Dos revisiones del argumento corregido no dejaron objeciones matemáticas abiertas. No son una revisión humana independiente ni una certificación formal.

Desde el repositorio, ejecutar **python verify.py**. Se verificaron las identidades por aritmética racional e interpolación de grado acotado. Dos métodos de conteo coincidieron para $1\le m\le2000$. Se verificó la inclusión en la enumeración completa para $1\le m\le400$. El máximo hasta dos millones fue 36, por primera vez en 1 296 378. Los cinco niveles de prueba $729v^{12}$ dieron 6, 24, 30, 96 y 84 ternas totales. Estos datos son controles finitos.

El control final parte de una copia limpia del repositorio. Se ejecutan ambos programas con Python sin dependencias externas y se coteja cada línea con los dos archivos de salida que acompañan esta versión. Una diferencia invalida la reproducción y debe investigarse antes de usar las tablas.

## Estado y siguiente paso concreto

- **Incondicional.** Conteo exacto de la familia de Mahler, cota inferior $M_3(X)\ge6\cdot3^{-1/6}X^{1/12}-O(1)$ y cota $O(n^{1/18})$ para las ternas restantes en cualquier conjunto proyectivo cerrado propio y fijo de direcciones.
- **Bajo el lema citado.** $M_3(X)=6\cdot3^{-1/6}X^{1/12}+O(X^{1/18})$, con fórmula puntual y descripción de los valores límite. No se obtiene el crecimiento para todos los grados.
- **Obstáculo matemático.** Sin el insumo externo falta controlar los puntos situados fuera de cualquier conjunto proyectivo propio prefijado. Una tabla de ejemplos no aporta esa uniformidad.
- **Mejora tras la revisión.** El primer borrador daba $O(n^{1/15})$ para niveles cúbicos. El [suplemento](QUINTIC.md) excluye las identidades no triviales de grado cinco mediante dos formas normales y análisis local en 7. Se contemplan raíces dobles y coeficientes no enteros. Para la parte finita, **python quintic.py** contrasta los 2646 candidatos con los 16 807 cuadrados de polinomios mónicos de grado cinco sobre el cuerpo de siete elementos y con una reconstrucción coeficiente a coeficiente. Un revisor independiente reprodujo el descarte. En la primera versión, omitir el suplemento mantenía el término principal con el primer error. Ahora se dispone de una segunda demostración.
- **Siguiente paso concreto.** Examinar cualquier objeción a la deducción condicionada y al lema de grado cinco cuando llegue la evaluación. Para afinar la cota, investigar el grado seis. En (3), las posibilidades son $j=0$ y $j=3$. El caso constante se trata por la misma derivación que en el grado tres. Para $j=3$ clasificar los restos de $z$ módulo el polinomio cúbico $s$ y comprobar si alguna identidad admite tres coordenadas positivas. En la reducción global se podría pasar de $d=12$ a $d=14$ únicamente después de resolver ese caso.
