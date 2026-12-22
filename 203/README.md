# Erdős 203 · El tablero de los primos

**Revisión del 22 de diciembre de 2026 · Frank Luis Villarreal Villón**

[Ejemplo de seis primos y prueba del reparto](JOINT-LIFT.md) · [Control de 90 aciertos entre 2856](lift_example.py). Los 6550 mejoran la cota de 1200 para la misma clase pura.

**Resultado parcial para revisión.** Si una lista finita de divisores primos cubre todos los pares de exponentes, necesita al menos **6550 primos mayores que 3**. Al menos **4824** deben tener órdenes fuera del conjunto de 64 318 órdenes estudiados. El problema de existencia sigue abierto.

- [Aplicación interactiva](https://franhzjo.github.io/problem-erdos/203/)
- [Demostración en inglés](PROOF.md)
- [Bitácora de investigación](RESEARCH.md)
- [Certificado numérico](certificate.txt)
- [Problema original y contribuciones previas](https://erdosproblemaday.com/problem/203)

## What is proved

A pure finite cover by at most one divisibility class per prime needs at least **6,550 primes above 3**, including **4,824 outside the tested pool**. This is a lower bound. No covering of that size is asserted to exist. Hybrid constructions using algebraic factorizations and the existence of an integer without any finite prime certificate remain outside the result.

The proof uses conditional sampling of prime coordinates, a pairwise bound on the resulting loss and an allocation of half of each pair's cost to each endpoint. The tested pool contains 10,409 distinct primes. The upper bound for its weighted coverage is 0.814496020654. This number is for an explicitly described family of sampling measures. It is not the natural density.

## Exact reproduction

Use Python 3.11 or newer in this directory. No dependencies or network access are needed. The table checks include large integer gcds and may take several minutes. Both verification commands are essential.

~~~sh
python verify_pool.py
python verify.py
python test_checks.py
python lift_example.py
~~~

The pool check can be split into `python verify_pool.py small` and `python verify_pool.py extra`. Expect 9,299 small rows, including 5,713 through order 35,000, and 1,110 extra rows. The two gcd scans cover 60,000 and 4,318 orders. Compare the other outputs with [certificate.txt](certificate.txt) and [controls.txt](controls.txt).

To regenerate tables without changing the checked copies, run the following in a fresh working directory containing the code and data. The second command reads the provided small table.

~~~sh
python census.py 60000 > small-rebuilt.txt
python extend.py > extra-rebuilt.txt
~~~

Use UTF-8 or ASCII when redirecting output. Compare the integer pairs to [orders.txt](orders.txt) and [additional.txt](additional.txt). The verifier checks the tables directly and does not rely on the generation algorithms.

## App and checks

Open [index.html](index.html) in a browser. Select a square or use the arrow keys. The four-prime game uses exact integers. The proof panel displays the certified bounds for all 12 orbits. Its optional check uses Node.js 18 or later.

~~~sh
node test_app.cjs
~~~

The challenge with four primes is a teaching example. Direct enumeration checks 5,184 target tuples and finds a minimum of 678 holes. The main theorem uses the full census and an analytic bound beyond it.

## Attribution

Project commissioned by **Frank Luis Villarreal Villón**. OpenAI Codex developed the argument, wrote the code and ran the tests. A separate instance of the same model reviewed the proof adversarially and independently recomputed the numerical bounds. The two full gcd checks were run by the main instance. Human peer review, formal verification and priority are not claimed.
