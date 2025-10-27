import os
import numpy as np
import matplotlib
matplotlib.use("Agg")  # Backend no interactivo
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401 (registra proyección 3d)

def torus(R=1.0, r=0.35, nu=100, nv=100):
    u = np.linspace(0, 2*np.pi, nu)
    v = np.linspace(0, 2*np.pi, nv)
    U, V = np.meshgrid(u, v)
    X = (R + r*np.cos(V)) * np.cos(U)
    Y = (R + r*np.cos(V)) * np.sin(U)
    Z = r * np.sin(V)
    return X, Y, Z

def main():
    os.makedirs("output", exist_ok=True)

    X, Y, Z = torus(R=1.0, r=0.35, nu=200, nv=100)

    fig = plt.figure(figsize=(7, 5), dpi=150)
    ax = fig.add_subplot(111, projection="3d")

    # Superficie
    ax.plot_surface(X, Y, Z, linewidth=0, antialiased=True)

    # Ejes y etiquetas
    ax.set_title("Superficie 3D: Toro")
    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.set_zlabel("Z")
    ax.set_box_aspect((1,1,1))

    plt.tight_layout()
    plt.savefig("output/torus_3d.png")

if __name__ == "__main__":
    main()
