# Erdős 322 · Tres cubos positivos

**Frank Luis Villarreal Villón** · 21 de diciembre de 2026 · Resultado parcial propuesto para revisión

¿Cuántas ternas ordenadas de enteros positivos pueden dar la misma suma de cubos? El problema [#322](https://erdosproblemaday.com/problem/322) también pide el orden de crecimiento para otros grados. Esta nota estudia el máximo del caso cúbico.

- [Aplicación interactiva en español](index.html). Descarga el HTML y ábrelo con tu navegador. Los cálculos funcionan sin conexión.
- [Prueba matemática del resultado parcial en inglés](PROOF.md)
- **22 de diciembre de 2026** · [Prueba racional alternativa y guía de geometría](RESULTANT.md) · [Verificador de determinantes](resultant.py)
- [Lema de grado cinco](QUINTIC.md), [programa](quintic.py) y [comprobación](quintic-results.txt)
- [Síntesis y demostración en español](Erdos322.pdf)
- [Bitácora y antecedentes](RESEARCH.md)
- [Verificación reproducible](verify.py) y [salida de referencia](results.txt)

## Resultado

Escribimos $r_3(n)$ para el número de ternas y $M_3(X)$ para su máximo hasta $X$. Bajo la hipótesis débil de Bombieri–Lang, usando el lema 4.1 de Davidson y Wooley, obtenemos

$$
M_3(X)=6\cdot 3^{-1/6}X^{1/12}+O(X^{1/18}).
$$

Para $n=m^3$, sea $t$ el mayor entero positivo tal que $t^4$ divide a $9m$. La familia de Mahler y sus permutaciones aportan exactamente $6\lfloor t/\sqrt[3]{9}\rfloor$ ternas. Este conteo y la cota para cualquier curva proyectiva fija de direcciones son incondicionales. La cota global para las demás ternas depende del insumo mencionado.

En $729=1^3+8^3+6^3$, las seis permutaciones agotan todas las representaciones positivas. En $2\,985\,984=144^3$ la familia aporta 12 de las 24 ternas posibles. El término de error importa incluso en ejemplos de la progresión que da la constante óptima.

## Una visita de cinco minutos

1. **Explorar.** Cambia el orden de 1, 6 y 8. Separa las capas de los cubos. Compara el caso 729 con 10, donde hay dos bases idénticas. Prueba con 4 para ver qué sucede sin soluciones.
2. **Construir.** Elige la escala 2 y cambia el parámetro entero. Usa «Ver todas» para comparar los 12 órdenes de Mahler con las 24 ternas de ese nivel.
3. **Demostración.** Recorre los seis pasos. En el último puedes activar y desactivar la hipótesis débil de Bombieri–Lang para comprobar qué conclusión depende de ella.
4. **Verificar.** Recalcula los récords hasta dos millones y los 2646 casos módulo 7. La pestaña Fuentes permite guardar la tabla de los cinco niveles en CSV.

El explorador admite enteros positivos hasta $10^{12}$. La escala de los tres cubos es común a cada terna. Para las aristas mayores de 12 no se dibuja la malla de unidades.

## Reproducción

Ejecutar desde la carpeta del proyecto con Python 3.10 o posterior, sin paquetes adicionales.

```sh
python verify.py
python quintic.py
python resultant.py
```

El programa usa fracciones exactas para la eliminación algebraica y números enteros para los recuentos. Comprueba el polinomio de Mahler, dos conteos de sus parámetros, las ternas ordenadas y la búsqueda exhaustiva hasta dos millones. El segundo programa certifica los 2646 casos de la reducción módulo 7. El tercero prueba las dos identidades de determinantes mediante interpolación exacta y permite omitir el análisis local. Sin ninguna de las dos demostraciones de grado cinco, la prueba conserva la constante principal con un error de orden $X^{1/15}$. Los recuentos numéricos en intervalos acotados no establecen el comportamiento asintótico.

La prueba independiente de las funciones de la aplicación requiere Node.js 18 o posterior. No hace falta instalar paquetes.

```sh
node test_app.cjs
```

Compara la enumeración ordenada directa con el buscador y el cálculo de récords hasta 10 000. Verifica la familia para todas las raíces cúbicas enteras del intervalo de la app, los cinco niveles del programa Python y los conteos de las dos formas normales en el cuerpo de siete elementos.

## Autoría y alcance

La investigación, redacción y programación fueron realizadas por OpenAI Codex (GPT-6) por encargo de Frank Luis Villarreal Villón. Instancias separadas del mismo modelo hicieron la revisión adversarial. Quedan pendientes la evaluación matemática externa y la comprobación de prioridad. Para la respuesta negativa ya conocida a la pregunta universal, véanse [Kuosa, pp. 1–2](https://hexagonmath.org/2612.02499v1) y la referencia 10 de ese trabajo.

## Otras notas del proyecto

- [203 · El tablero de los primos](https://franhzjo.github.io/problem-erdos/203/) · [Lema conjunto](203/JOINT-LIFT.md)
- [217 · El orden de los puntos](https://franhzjo.github.io/problem-erdos/217/) · [Lema del grafo](217/CLIQUE.md) · [Nueva cota](217/TERMINALS.md)
