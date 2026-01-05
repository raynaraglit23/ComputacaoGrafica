# main.py
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from scene import Scene

def plotar(vertices, triangulos, cor):
    vertices = np.array(vertices)

    faces = [[vertices[i] for i in tri] for tri in triangulos]

    fig = plt.figure(figsize=(8, 8))
    ax = fig.add_subplot(111, projection='3d')

    mesh = Poly3DCollection(
        faces,
        facecolors=cor,
        edgecolors='black',
        linewidths=0.2,
        alpha=0.9
    )

    ax.add_collection3d(mesh)

    x, y, z = vertices[:, 0], vertices[:, 1], vertices[:, 2]

    max_range = max(
        np.ptp(x),
        np.ptp(y),
        np.ptp(z)
    ) / 2.0

    mid_x = (x.max() + x.min()) / 2.0
    mid_y = (y.max() + y.min()) / 2.0
    mid_z = (z.max() + z.min()) / 2.0

    ax.set_xlim(mid_x - max_range, mid_x + max_range)
    ax.set_ylim(mid_y - max_range, mid_y + max_range)
    ax.set_zlim(mid_z - max_range, mid_z + max_range)

    ax.set_box_aspect([1, 1, 1])

    ax.set_xlabel('X')
    ax.set_ylabel('Y')
    ax.set_zlabel('Z')

def unir_objetos(objetos):
    vertices_scene = []
    triangulos_scene = []

    offset = 0
    for verts, tris in objetos:
        vertices_scene.extend(verts)
        for tri in tris:
            triangulos_scene.append([
                tri[0] + offset,
                tri[1] + offset,
                tri[2] + offset
            ])
        offset += len(verts)

    return vertices_scene, triangulos_scene

scene = Scene()

# 1️⃣ Objetos individuais
cores = ['lightblue', 'lightgreen', 'lightcoral']
nomes = ['Cubo', 'Toro', 'Cano']

for (obj, cor, nome) in zip(scene.objetos, cores, nomes):
    verts, tris = obj
    plotar(verts, tris, cor)
    plt.title(nome)
    plt.show()

# 2️⃣ Cena composta
vertices_scene, triangulos_scene = unir_objetos(scene.objetos)
plotar(vertices_scene, triangulos_scene, cor='pink')
plt.title('Cena Composta')
plt.show()

