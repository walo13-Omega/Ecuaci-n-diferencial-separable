"""
Ecuación Diferencial Separable — Solución Analítica vs Método de Euler
=======================================================================
Ecuación: dy/dt = -2ty        y(0) = 1
Solución exacta: y(t) = e^(-t²)

Intervalo: t ∈ [0, 1]   |   Paso de Euler: h = 0.2
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec

# ─── Parámetros ────────────────────────────────────────────────────────────────
t0, t_end = 0.0, 1.0
y0 = 1.0          # condición inicial
h  = 0.2          # paso de Euler

# ─── Definición del problema ───────────────────────────────────────────────────
def f(t, y):
    """Lado derecho de la EDO: dy/dt = -2ty"""
    return -2 * t * y

def exact(t):
    """Solución analítica exacta: y(t) = e^(-t²)"""
    return np.exp(-t**2)

# ─── Método de Euler ───────────────────────────────────────────────────────────
def euler(f, t0, y0, h, t_end):
    """
    Implementación del método de Euler de paso fijo.

    Parámetros
    ----------
    f      : función f(t, y) = dy/dt
    t0     : tiempo inicial
    y0     : valor inicial y(t0)
    h      : tamaño del paso
    t_end  : tiempo final

    Retorna
    -------
    t_vals : array de tiempos
    y_vals : array de aproximaciones y_n
    """
    n      = int(round((t_end - t0) / h))
    t_vals = np.array([t0 + i * h for i in range(n + 1)])
    y_vals = np.zeros(n + 1)
    y_vals[0] = y0

    for i in range(n):
        y_vals[i + 1] = y_vals[i] + h * f(t_vals[i], y_vals[i])

    return t_vals, y_vals

# ─── Cálculo ───────────────────────────────────────────────────────────────────
t_euler, y_euler = euler(f, t0, y0, h, t_end)
t_fine   = np.linspace(t0, t_end, 400)
y_exact  = exact(t_fine)
y_exact_at_euler = exact(t_euler)
errors   = np.abs(y_euler - y_exact_at_euler)

# ─── Tabla de resultados ───────────────────────────────────────────────────────
header = f"\n{'t':>6} | {'y_euler':>12} | {'y_exacta':>12} | {'|error|':>12}"
sep    = "-" * 48
print("=" * 48)
print("  EDO: dy/dt = -2ty,   y(0) = 1")
print("  Solución exacta: y(t) = exp(-t²)")
print("=" * 48)
print(header)
print(sep)
for t, ye, ya, err in zip(t_euler, y_euler, y_exact_at_euler, errors):
    print(f"{t:>6.2f} | {ye:>12.8f} | {ya:>12.8f} | {err:>12.2e}")
print(sep)
print(f"\nError máximo en [0, 1] con h={h}: {errors.max():.4e}")
print(f"Error promedio                  : {errors.mean():.4e}")

# ─── Gráfica ───────────────────────────────────────────────────────────────────
fig = plt.figure(figsize=(11, 8), facecolor="#0b0b16")
gs  = gridspec.GridSpec(2, 2, figure=fig, hspace=0.42, wspace=0.36)

DARK  = "#0b0b16"
GRID  = "#1e1e2a"
TEXT  = "#c8c4b8"
MUTED = "#5a5850"
GOLD  = "#EF9F27"
TEAL  = "#5DCAA5"
CORAL = "#F0997B"
PURPLE= "#AFA9EC"

def style_ax(ax, title):
    ax.set_facecolor(DARK)
    for s in ax.spines.values():
        s.set_edgecolor(GRID)
    ax.tick_params(colors=MUTED, labelsize=8)
    ax.xaxis.label.set_color(MUTED)
    ax.yaxis.label.set_color(MUTED)
    ax.set_title(title, color=TEXT, fontsize=10, pad=8)
    ax.grid(True, color=GRID, linewidth=0.5)

# ── Panel 1: Solución analítica vs Euler ──────────────────────────────────────
ax1 = fig.add_subplot(gs[0, :])
ax1.plot(t_fine, y_exact, color=TEAL, lw=2, label="Solución exacta  y = e$^{-t²}$", zorder=3)
ax1.plot(t_euler, y_euler, "o--", color=GOLD, lw=1.5, ms=7,
         markeredgecolor="#0b0b16", markeredgewidth=1,
         label=f"Euler (h = {h})", zorder=4)
for t, ye, ya in zip(t_euler, y_euler, y_exact_at_euler):
    ax1.vlines(t, min(ye, ya), max(ye, ya), color=CORAL,
               lw=1.2, alpha=0.7, zorder=2)
ax1.set_xlabel("t")
ax1.set_ylabel("y(t)")
leg = ax1.legend(facecolor="#15151e", edgecolor=GRID, labelcolor=TEXT, fontsize=9)
style_ax(ax1, "dy/dt = −2ty   |   y(0) = 1   |   Intervalo [0, 1]")

# ── Panel 2: Error absoluto ────────────────────────────────────────────────────
ax2 = fig.add_subplot(gs[1, 0])
ax2.bar(t_euler, errors, width=0.06, color=CORAL, alpha=0.85, zorder=3)
ax2.plot(t_euler, errors, "o-", color=GOLD, lw=1.2, ms=5, zorder=4)
for t, e in zip(t_euler, errors):
    ax2.text(t, e + 0.00004, f"{e:.2e}", color=MUTED, fontsize=7, ha="center", va="bottom")
ax2.set_xlabel("t")
ax2.set_ylabel("|error|")
style_ax(ax2, "Error absoluto  |y_euler − y_exacta|")

# ── Panel 3: Campo vectorial + trayectorias ────────────────────────────────────
ax3 = fig.add_subplot(gs[1, 1])
tv, yv = np.meshgrid(np.linspace(0, 1, 14), np.linspace(0, 1.05, 14))
dT = np.ones_like(tv)
dY = f(tv, yv)
norm = np.sqrt(dT**2 + dY**2)
ax3.quiver(tv, yv, dT / norm, dY / norm,
           color=GRID, width=0.003, headwidth=4, alpha=0.7)
ax3.plot(t_fine, y_exact, color=TEAL, lw=2, label="Exacta")
ax3.plot(t_euler, y_euler, "o--", color=GOLD, lw=1.5, ms=6,
         markeredgecolor=DARK, markeredgewidth=0.8, label="Euler")
ax3.set_xlim(0, 1); ax3.set_ylim(0, 1.1)
ax3.set_xlabel("t"); ax3.set_ylabel("y")
ax3.legend(facecolor="#15151e", edgecolor=GRID, labelcolor=TEXT, fontsize=8)
style_ax(ax3, "Campo vectorial  dy/dt = −2ty")

fig.suptitle("Ecuación Diferencial Separable  —  Solución Analítica vs Método de Euler",
             color=TEXT, fontsize=12, y=0.98, fontweight="bold")

plt.savefig("resultado_ode_euler.png", dpi=150, bbox_inches="tight",
            facecolor=DARK, edgecolor="none")
plt.close()
print("\nGráfica guardada como: resultado_ode_euler.png")
