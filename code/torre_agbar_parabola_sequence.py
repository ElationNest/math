# agbar_envelope_parabolas.py
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from typing import Callable, Optional, List, Tuple

# ---------- Target half-width models w(y) ----------
def w_linear(y, H, w_base, w_top):
    return w_base + (w_top - w_base) * (y / H)

def w_quadratic(y, H, w_base, w_top, pinch=0.35):
    t = y / H
    w_lin  = w_linear(y, H, w_base, w_top)
    w_quad = w_base + (w_top - w_base) * (t**2)
    return (1 - pinch) * w_lin + pinch * w_quad

def w_from_table(y, table_df):
    y = np.asarray(y)
    return np.interp(np.clip(y, table_df["y"].min(), table_df["y"].max()),
                     table_df["y"].values, table_df["w"].values)

# ---------- Build downward-opening parabolas ----------
def build_downward_parabolas(H: float,
                             N: int,
                             w_func: Callable[[np.ndarray], np.ndarray],
                             k_top: Optional[float] = None) -> List[Tuple[float,float]]:
    """
    Returns list of (a_n, k_n) for y_n(x) = k_n - a_n x^2.
    Vertices k_n are uniformly spaced: k_n = H - n*Δy (top to bottom).
    We enforce y_n(±w(k_n-Δy)) = k_n - Δy  => a_n = Δy / w^2.
    """
    pieces = []
    dy = H / N
    for n in range(N):
        k_n = H - n*dy
        y_ref = k_n - dy  # a bit below the vertex
        w_ref = float(w_func(np.array([y_ref]))[0])
        w_ref = max(w_ref, 1e-6)
        a_n = dy / (w_ref**2)
        pieces.append((a_n, k_n))
    return pieces

# ---------- Plot all parabolas and their envelope ----------
def plot_envelope(H: float,
                  w_func: Callable[[np.ndarray], np.ndarray],
                  pieces: List[Tuple[float,float]],
                  x_pad: float = 1.1,
                  title: str = ""):
    ys = np.linspace(0, H, 800)
    ws = w_func(ys)
    xmax = float(ws.max()) * x_pad

    # Grid of x,y for envelope visualization
    x = np.linspace(-xmax, xmax, 800)
    Yenv = -1e9 * np.ones_like(x)

    # Compute envelope along x by maximizing over n
    for (a, k) in pieces:
        y_curve = k - a * x**2
        Yenv = np.maximum(Yenv, y_curve)

    # Plot
    fig, ax = plt.subplots(figsize=(7, 9))
    ax.plot(+ws, ys, 'k', lw=2, label='Target +w(y)')
    ax.plot(-ws, ys, 'k', lw=2)

    # Draw many parabolas faintly
    cmap = plt.cm.viridis(np.linspace(0.15, 0.85, len(pieces)))
    for (a, k), c in zip(pieces, cmap):
        xs = np.linspace(-xmax, xmax, 200)
        ax.plot(xs, k - a*xs**2, color=c, lw=1, alpha=0.6)

    # Envelope as a thick curve
    ax.plot(x, Yenv, color='crimson', lw=3, label='Envelope (max of parabolas)')

    ax.set_aspect('equal')
    ax.set_xlim(-xmax, xmax)
    ax.set_ylim(0, H)
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.grid(True, alpha=0.25)
    ax.set_title(title or "Downward parabolic envelope approximation")
    ax.legend(loc='lower left')
    plt.tight_layout()
    plt.show()

# ---------- Desmos helpers ----------
def desmos_parabola_lines(pieces: List[Tuple[float,float]], digits=6) -> List[str]:
    # y = k - a x^2    (no domain restriction; envelope comes from max)
    lines = []
    for idx, (a, k) in enumerate(pieces, start=1):
        s = f"y_{idx}(x) = {round(k, digits)} - {round(a, digits)} x^2"
        lines.append(s)
    return lines

def desmos_envelope_line(num: int) -> str:
    # max(y_1(x), y_2(x), ..., y_num(x))   (nest if needed)
    # Desmos often accepts max with many args; if too many, nest by hand.
    names = ", ".join([f"y_{i}(x)" for i in range(1, num+1)])
    return f"y_env(x) = max({names})"

# ---------- Demo runner ----------
def run_demo():
    # Geometry (arbitrary units; scale won’t matter)
    H = 100.0
    w_base = 30.0   # half-width at base
    w_top  = 10.0   # half-width at top

    # Choose your width model
    model = "quadratic"   # "linear" or "quadratic"
    pinch = 0.35          # 0 => linear; >0 pinches midsection

    def w_func(y):
        if model == "linear":
            return w_linear(y, H, w_base, w_top)
        else:
            return w_quadratic(y, H, w_base, w_top, pinch=pinch)

    for N in (6, 12, 24):
        pieces = build_downward_parabolas(H, N, w_func)
        plot_envelope(H, w_func, pieces,
                      title=f"Envelope of downward parabolas (N={N}, {model})")

                # Print Desmos equations for the 12-piece case (example)
        if N == 12:
                    print("\n--- Desmos definitions ---")
                    for line in desmos_parabola_lines(pieces):
                        print(line)
                    print(desmos_envelope_line(len(pieces)))
        
        if __name__ == "__main__":
            run_demo()