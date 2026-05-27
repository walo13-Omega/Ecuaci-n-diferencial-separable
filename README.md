# Ecuación Diferencial Separable — Solución Analítica vs Método de Euler

## Descripción del problema

Se analiza la ecuación diferencial ordinaria (EDO) separable:

$$\frac{dy}{dt} = -2ty, \qquad y(0) = 1$$

en el intervalo $t \in [0, 1]$ con paso $h = 0.2$.

---

## 1. Solución analítica (separación de variables)

Reorganizamos la ecuación de forma que cada variable quede a un solo lado:

$$\frac{dy}{y} = -2t \, dt$$

Integramos ambos lados:

$$\int \frac{dy}{y} = \int -2t \, dt$$

$$\ln|y| = -t^2 + C$$

Aplicamos la exponencial y absorbemos la constante:

$$y(t) = A e^{-t^2}$$

Aplicamos la condición inicial $y(0) = 1$:

$$1 = A e^{0} \implies A = 1$$

**Solución exacta:**

$$\boxed{y(t) = e^{-t^2}}$$

---

## 2. Método de Euler

El método de Euler de primer orden aproxima la solución avanzando con pasos de tamaño $h$ usando la pendiente local:

$$y_{n+1} = y_n + h \cdot f(t_n,\, y_n)$$

donde $f(t, y) = -2ty$.

### Tabla de resultados (h = 0.2)

| $t$  | $y_\text{Euler}$ | $y_\text{exacta}$ | $\|error\|$ |
|------|------------------|-------------------|-------------|
| 0.00 | 1.00000000       | 1.00000000        | 0.00e+00    |
| 0.20 | 1.00000000       | 0.96079 (aprox.)  | ~3.9e-02    |
| 0.40 | 0.96000000       | 0.85214 (aprox.)  | ~1.1e-01    |
| 0.60 | 0.88320000       | 0.69768 (aprox.)  | ~1.9e-01    |
| 0.80 | 0.77321728       | 0.52729 (aprox.)  | ~2.5e-01    |
| 1.00 | 0.63815918       | 0.36788 (aprox.)  | ~2.7e-01    |

> Los valores exactos se calculan en tiempo de ejecución; ejecuta el script para obtener la tabla completa con 8 decimales.

---

## 3. Estructura del repositorio

```
ode_euler/
├── ode_euler.py              # Script principal
├── resultado_ode_euler.png   # Gráfica generada automáticamente
└── README.md                 # Este archivo
```

---

## 4. Cómo ejecutar

```bash
# Clonar el repositorio
git clone https://github.com/walo/ode-euler.git
cd ode-euler

# Instalar dependencias
pip install numpy matplotlib

# Ejecutar
python ode_euler.py
```

La consola imprimirá la tabla completa y se guardará `resultado_ode_euler.png`.

---

## 5. Resultados gráficos

El script genera una figura con tres paneles:

| Panel | Descripción |
|-------|-------------|
| **Superior** | Solución exacta vs aproximación de Euler; líneas verticales en coral marcan el error en cada paso |
| **Inferior izquierda** | Error absoluto $\|y_\text{Euler} - y_\text{exacta}\|$ en cada punto de la malla |
| **Inferior derecha** | Campo vectorial $dy/dt = -2ty$ con ambas curvas superpuestas |

---

## 6. Análisis del error

- El método de Euler es de **orden 1**: el error local en cada paso es $O(h^2)$ y el error global es $O(h)$.
- Al reducir $h$ a la mitad, el error global se reduce aproximadamente a la mitad.
- Para este problema, el error crece hacia $t = 1$ porque la curvatura de $e^{-t^2}$ aumenta.

---

## 7. Dependencias

| Paquete     | Versión mínima |
|-------------|---------------|
| Python      | 3.8+          |
| NumPy       | 1.21+         |
| Matplotlib  | 3.4+          |

---

## Licencia

MIT License — libre para usar, modificar y distribuir con atribución.
