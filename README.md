# EDO separable y aproximación con Euler

Proyecto para el foro del Checkpoint 8 de Ecuaciones Diferenciales.

Se estudia el problema de valor inicial

$$
\frac{dy}{dt}=-2y,\qquad y(0)=1,\qquad 0\leq t\leq 1.
$$

Puede representar una cantidad que disminuye a una tasa proporcional a su valor, con constante de decaimiento de 2 por unidad de tiempo. Los valores son ilustrativos.

## Solución analítica mediante separación de variables

Para una solución con $y\ne 0$, separar e integrar:

$$
\frac{dy}{y}=-2\,dt,
\qquad \ln|y|=-2t+C,
\qquad y=Ce^{-2t}.
$$

La condición $y(0)=1$ da $C=1$, de modo que

$$
\boxed{y(t)=e^{-2t}}.
$$

El uso de la misma letra $C$ renombra la constante tras exponentiar. La solución de equilibrio $y=0$, excluida al dividir por $y$, se considera por separado; no satisface el dato inicial de este problema.

La comprobación directa da $y'=-2e^{-2t}=-2y$ y $y(0)=1$.

## Método de Euler explícito

Con $h=0.2$, $t_n=nh$ y $y_0=1$:

$$
y_{n+1}=y_n+h(-2y_n)=0.6y_n,
\qquad y_n=0.6^n.
$$

Se realizan **5 pasos y se obtienen 6 puntos**, incluido el inicial. El código calcula cada instante desde el índice entero, sin incrementar repetidamente una variable de tiempo.

| n | t | Euler | Exacta | Error absoluto |
|---|---|---|---|---|
| 0 | 0.0 | 1.000000000 | 1.000000000 | 0.000000000 |
| 1 | 0.2 | 0.600000000 | 0.670320046 | 0.070320046 |
| 2 | 0.4 | 0.360000000 | 0.449328964 | 0.089328964 |
| 3 | 0.6 | 0.216000000 | 0.301194212 | 0.085194212 |
| 4 | 0.8 | 0.129600000 | 0.201896518 | 0.072296518 |
| 5 | 1.0 | 0.077760000 | 0.135335283 | 0.057575283 |

En $t=1$, Euler produce 0.07776 frente al valor exacto aproximado de 0.135335283. El error absoluto final es aproximadamente 0.057575283; el error máximo en los seis puntos es aproximadamente 0.089328964. En este ejemplo Euler predice un decaimiento más rápido. El factor 0.6 está dentro del intervalo de estabilidad $|1-2h|<1$, pero estabilidad no significa error pequeño.

## Ejecución

Se requiere Python 3; no se necesitan paquetes externos.

```sh
python euler.py
```

Para guardar o regenerar la tabla:

```sh
python euler.py --csv resultados.csv
```

El programa comprueba el número de puntos, los extremos del intervalo y la recurrencia $y_n=0.6^n$, además de imprimir la tabla y los errores. La solución exacta sirve como referencia para evaluar la aproximación.

## Archivos

- `euler.py`: implementación y comprobaciones locales.
- `resultados.csv`: resultados de la ejecución incluida.
- `.gitignore`: exclusiones habituales de archivos temporales de Python.
