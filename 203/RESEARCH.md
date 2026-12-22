# Erdős 203 · Bitácora de investigación

## Revisión del 22 de diciembre de 2026

El [lema de elevación conjunta](JOINT-LIFT.md) se comprueba con 5, 7, 13, 19, 67 y 89. El programa lift_example.py usa directamente potencias y reproduce 90/2856. Los cálculos completos vuelven a cubrir 60 000 + 4318 órdenes y a dar 6550. La nota de [Nguyễn Tuấn Ngọc](https://github.com/tuanngocfun/open_solving/blob/3696c5e1078f78bc57ed55fb153dae42257d4e50/erdos-203/combined-screen/notes/MOD36_CARDINALITY1200.md) impone la misma definición de cubierta pura. Su mínimo anterior era 1200.

La lectura adversarial detectó una ambigüedad. El máximo visible de 45 solo concierne a la máscara fijada. Variar los cuatro objetivos iniciales puede dar 54. La prueba tampoco multiplica dos probabilidades marginales cuando ambas ecuaciones necesitan más cifras en el mismo primo. La identidad del corte explica por qué sobran medias cargas en lugar de faltar términos.

**Siguiente paso.** Acotar simultáneamente las probabilidades de grupos de órdenes sin límite superior. La divergencia de la suma uniforme impide deducir imposibilidad global del censo actual.

21 de diciembre de 2026 · Proyecto de Frank Luis Villarreal Villón, con OpenAI Codex.

## Elección

Se revisaron el [tablero](https://erdosproblemaday.com/board?state=open) y la [base de datos](https://github.com/teorth/erdosproblems). Se descartaron el 322, ya tratado en otro proyecto, el 341 y el 373, que tienen respuestas publicadas o anunciadas. También se descartó el 213. El [teorema condicional de Ascher, Braune y Turchet](https://arxiv.org/abs/1901.02616), combinado con el [anuncio de diciembre](https://github.com/openai/math/tree/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026), ya daría una respuesta negativa. No se presupone aquí la verificación de ese anuncio.

## Problema único de investigación

[Problema 203](https://erdosproblemaday.com/problem/203). ¿Existe un entero positivo m, coprimo con 6, tal que para todo par de enteros k, l ≥ 0 el número m·2^k·3^l+1 sea compuesto? Se entiende m positivo, como exige la interpretación aritmética. Un recubrimiento finito por divisores primos sería suficiente tras escoger m por el teorema chino del resto y hacerlo bastante grande. Podrían existir otras soluciones.

## Punto de partida

- [Erdős y Graham, problema 203 en la recopilación de Bloom](https://www.erdosproblems.com/203).
- [veljjanoski/erdos203](https://github.com/veljjanoski/erdos203), búsqueda por períodos.
- [Dossier del portal](https://erdosproblemaday.com/problem/203) con sus informes de octubre y las revisiones de diciembre. [Nguyễn Tuấn Ngọc](https://github.com/tuanngocfun/open_solving/tree/3696c5e1078f78bc57ed55fb153dae42257d4e50/erdos-203) establece, según la revisión del 10 de diciembre, un mínimo de 1200 primos mayores que 3 y excluye los órdenes conjuntos hasta 35000. Revisar actualizaciones.

## Exploración y cambio de estrategia

El primer intento fue combinar eliminaciones de rectas en coordenadas independientes y optimización lineal sobre los residuos módulo 36. Con 5713 primos de orden hasta 35000, el piloto dio una suma de cotas de aproximadamente 1,084 para una elección de desplazamientos. Quedar por encima de 1 impide deducir que hay un par libre. La optimización en coma flotante no se usa en la prueba.

El segundo intento agrupó los primos por el mayor factor primo de su orden. Se elige una coordenada después de ver cuáles de las condiciones anteriores se cumplen. La pérdida por un grupo se acota contando pares de condiciones simultáneamente activas. El método procede del trabajo sobre distorsión de [Balister, Bollobás, Morris, Sahasrabudhe y Tiba](https://arxiv.org/abs/2211.01417).

Una primera fórmula para dos condiciones con elevaciones simultáneas en 2 o 3 era insegura. Una ecuación adicional puede aparecer al restar las dos congruencias. Se sustituyó por la cota puntual 1296 dividida por el tamaño del soporte. La fórmula afinada solo se usa si en cada una de esas dos coordenadas como máximo una fila necesita elevarse.

## Resultado parcial revisado

El censo tiene 9299 filas hasta 60000. Se añaden 4318 órdenes excepcionales por encima de ese corte, con 1110 filas. Se ejecutaron por separado las dos ramas de verify_pool.py. Todos los residuos finales de mcd fueron 1. En las dos ejecuciones de la cota sobre el censo completo el máximo fue 81449602065400 / 10^14. Se comprobó el reparto de costes a los extremos de cada par. La lista debe contener al menos 6550 primos mayores que 3 y al menos 4824 con órdenes fuera del conjunto de 64 318 órdenes. La mejora frente a la [nota del 10 de diciembre](https://erdosproblemaday.com/submission/vcmt52) se refiere a recubrimientos puros. No se afirma prioridad.

## Revisión adversarial

Otra instancia de OpenAI Codex recibió el enunciado candidato y los archivos sin un dictamen previo. Usó un programa separado para calcular las 12 órbitas, los 9 límites locales, las 10 409 filas seleccionadas y los 362 809 pares. Reprodujo las 12 líneas de resultados numéricos. No volvió a ejecutar el censo completo de mcd, que se comprobó en el proceso principal.

- Para pesos fraccionarios se incluyó el argumento de Bernoulli y convexidad. El polinomio cuadrático para un contador entero no se puede aplicar directamente a un contador real.
- Se especificó que el muestreo depende de la subfamilia presente. Solo después se mayoran los costes con la tabla completa. Los dos extremos de cualquier par contado están presentes.
- Se precisó que los órdenes de las filas de la sección 5 dividen el módulo ambiente. Este se elige después de fijar la familia finita.
- Las comprobaciones negativas detectaron la omisión del primo 107, un orden incorrecto, un módulo compuesto y una fila duplicada. Se ensayaron 4096 casos fraccionarios de la desigualdad de pares.

La revisión interna terminó sin objeciones matemáticas abiertas. Queda la evaluación externa. No hubo revisión humana ni formalización en Lean.

## Experimento interactivo

La búsqueda directa por potencias modulares, sin normalizar desplazamientos, recorre los 5184 patrones para 5, 7, 13 y 19. Como mínimo quedan 678 de las 1296 casillas. El número 53 sirve como ejemplo óptimo del juego. Para ese mismo m, los exponentes k=1, ℓ=0 dan 107, que es primo. El juego ilustra el obstáculo sin resolver el problema.

## Bloqueo y próximo paso

No hay una cota a priori para el número de primos fuera del censo. Al sumarlos uno a uno deja de servir el argumento de masa. Tampoco se deduce que todo m válido deba tener una lista finita de divisores. La vía siguiente consiste en agrupar también las filas exteriores por el mayor factor q de su orden y acotar uniformemente la suma de las contribuciones de pares del apartado 4 sobre órdenes de la forma d·q^v con todos los factores de d menores que q. El paso difícil consiste en controlar la multiplicidad de primos de un mismo orden y los determinantes con factores comunes. Una estimación convergente podría extender el método a familias finitas de cualquier tamaño. Aun entonces habría que tratar las soluciones sin certificado finito.
