# Graficacion 2D y 3D en Python

## Descripcion general

Este proyecto presenta dos ejemplos básicos de graficación computacional utilizando Python dentro del entorno de desarrollo GitHub Codespaces.
Incluye un gráfico en dos dimensiones (curva Bézier mediante el algoritmo de De Casteljau) y un gráfico en tres dimensiones (superficie paramétrica tipo toro).
Ambos algoritmos generan imágenes en formato PNG, listas para su análisis o uso académico en la materia de Técnicas de Graficación.

---

## Estructura del proyecto

```
graficacion-2d-3d-python/
├─ requirements.txt
├─ README.md
├─ src/
│   ├─ bezier_2d.py
│   └─ torus_3d.py
├─ output/
│   └─ (se guardan las imagenes generadas)
```

---

## Requisitos

* Python 3.8 o superior
* GitHub Codespaces (o cualquier entorno con Python instalado)
* Librerías necesarias:

  * numpy
  * matplotlib

Instalación de dependencias:

```
pip install -r requirements.txt
```

---

## Ejecución del proyecto

Ejemplo 1: Curva Bézier 2D

```
python src/bezier_2d.py
```

Salida:
El archivo generado se guardará como `output/bezier_2d.png`.

Ejemplo 2: Superficie Toro 3D

```
python src/torus_3d.py
```

Salida:
El archivo generado se guardará como `output/torus_3d.png`.

---

## Descripción de los algoritmos

### Curva Bézier 2D (De Casteljau)

* Utiliza un conjunto de puntos de control definidos en coordenadas (x, y).
* El algoritmo interpola linealmente entre puntos hasta obtener un punto sobre la curva para cada valor de t.
* El resultado es una curva suave que depende de los puntos de control.

### Superficie Toro 3D

* Define una superficie paramétrica en función de dos variables: u y v.
* La ecuación del toro se basa en un radio mayor (R) y un radio menor (r).
* Los puntos generados se proyectan en un sistema tridimensional con ejes X, Y y Z.

---

## Resultados esperados

* **output/bezier_2d.png**: Imagen que muestra la curva Bézier y su polígono de control.
* **output/torus_3d.png**: Imagen tridimensional del toro, renderizada mediante proyección con `mplot3d`.

---

## Comandos de control de versiones

Para guardar el avance en GitHub:

```
git add .
git commit -m "Graficos 2D y 3D en Python"
git push
```