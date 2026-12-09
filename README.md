# Solución exacta y método de Euler

En este ejercicio comparo la solución exacta de una ecuación diferencial con los valores que se obtienen usando el método de Euler.

La ecuación elegida es:

$$
\frac{dy}{dt}=-2y,\qquad y(0)=1,\qquad 0\leq t\leq 1.
$$

Representa una cantidad que va disminuyendo a un ritmo proporcional a su valor. Al inicio, esa cantidad vale 1.

## Solución exacta

Primero separo las variables e integro ambos lados:

$$
\frac{dy}{y}=-2\,dt,
\qquad \ln|y|=-2t+C_1,
\qquad y=Ce^{-2t}.
$$

Como $y(0)=1$, la constante vale 1. La solución queda:

$$
\boxed{y(t)=e^{-2t}}.
$$

La solución $y=0$ se revisa aparte porque al separar se divide entre $y$, pero no cumple la condición inicial de este ejercicio.

Para comprobar el resultado, basta derivarlo: $y'=-2e^{-2t}=-2y$. También se cumple que $y(0)=1$.

## Aproximación con Euler

Uso el intervalo de 0 a 1, con un paso de $h=0.2$. La fórmula es:

$$
y_{n+1}=y_n+h(-2y_n)=0.6y_n,
\qquad y_n=0.6^n.
$$

Empiezo con $y_0=1$ y repito el cálculo cinco veces. Así obtengo seis puntos, contando el inicial.

| Paso | t | Euler | Solución exacta | Error absoluto |
|---|---|---|---|---|
| 0 | 0.0 | 1.000000 | 1.000000 | 0.000000 |
| 1 | 0.2 | 0.600000 | 0.670320 | 0.070320 |
| 2 | 0.4 | 0.360000 | 0.449329 | 0.089329 |
| 3 | 0.6 | 0.216000 | 0.301194 | 0.085194 |
| 4 | 0.8 | 0.129600 | 0.201897 | 0.072297 |
| 5 | 1.0 | 0.077760 | 0.135335 | 0.057575 |

Los valores de la tabla están redondeados a seis decimales. El error absoluto es la diferencia, en valor absoluto, entre Euler y la solución exacta.

Al llegar a $t=1$, Euler da 0.07776 y la solución exacta es aproximadamente 0.135335. El error es de 0.057575. En este caso, Euler hace que la cantidad disminuya más rápido de lo que indica la solución exacta. Reducir el paso ayudaría a mejorar la aproximación, aunque habría que hacer más cálculos.

## Cómo ejecutar el programa

Solo hace falta Python 3. No es necesario instalar librerías.

```sh
python euler.py
```

Para guardar los resultados en un archivo CSV:

```sh
python euler.py --csv resultados.csv
```

El código está en `euler.py` y la tabla completa está en `resultados.csv`.
