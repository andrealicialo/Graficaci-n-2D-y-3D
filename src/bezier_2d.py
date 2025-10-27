import os
import numpy as np
import matplotlib
matplotlib.use("Agg")  # Backend no interactivo (ideal en Codespaces)
import matplotlib.pyplot as plt

def de_casteljau(points, t):
    """Computa un punto sobre una Bezier usando De Casteljau.
    points: (N,2) puntos de control
    t: escalar [0,1]
    """
    pts = np.array(points, dtype=float)
    n = len(pts)
    for r in range(1, n):
        pts = (1 - t) * pts[:-1] + t * pts[1:]
    return pts[0]

def bezier_curve(points, samples=200):
    ts = np.linspace(0.0, 1.0, samples)
    curve = np.array([de_casteljau(points, t) for t in ts])
    return curve

def main():
    os.makedirs("output", exist_ok=True)

    # Puntos de control (puedes cambiarlos para ver formas distintas)
    control_points = np.array([
        [0.0, 0.0],
        [0.2, 0.8],
        [0.7, 0.2],
        [1.0, 1.0]
    ])

    curve = bezier_curve(control_points, samples=400)

    plt.figure(figsize=(6, 4), dpi=150)
    # Curva resultante
    plt.plot(curve[:,0], curve[:,1], linewidth=2, label="Bezier (De Casteljau)")
    # Poligono de control
    plt.plot(control_points[:,0], control_points[:,1], linestyle="--", marker="o", label="Poligono de control")

    plt.title("Curva Bezier 2D (De Casteljau)")
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.legend()
    plt.axis("equal")
    plt.tight_layout()
    plt.savefig("output/bezier_2d.png")
    # No plt.show() en Codespaces headless

if __name__ == "__main__":
    main()
