import math

class Cubo:
    def __init__(self, lado):
        self.vertices, self.triangulos = Cubo.cubo_malha(lado)

    @staticmethod
    def create_cubo(lado):
        vertices = [
            [0, 0, 0],               # 0
            [lado, 0, 0],            # 1
            [lado, lado, 0],         # 2
            [0, lado, 0],            # 3
            [0, 0, lado],            # 4
            [lado, 0, lado],         # 5
            [lado, lado, lado],      # 6
            [0, lado, lado]          # 7
        ]

        edges = [
            (0, 1), (1, 2), (2, 3), (3, 0),
            (4, 5), (5, 6), (6, 7), (7, 4),
            (0, 4), (1, 5), (2, 6), (3, 7)
        ]

        return vertices, edges

    @staticmethod
    def cubo_malha(lado):
        vertices, _ = Cubo.create_cubo(lado)

        triangulos = [
            [0, 2, 1], [0, 3, 2],     # base inferior
            [4, 5, 6], [4, 6, 7],     # base superior
            [0, 1, 5], [0, 5, 4],     # frente
            [3, 7, 6], [3, 6, 2],     # trás
            [0, 4, 7], [0, 7, 3],     # esquerda
            [1, 2, 6], [1, 6, 5]      # direita
        ]

        return vertices, triangulos


def normalize(v):
    norm = math.sqrt(sum(x*x for x in v))
    return [x / norm for x in v]

def cross(a, b):
    return [
        a[1]*b[2] - a[2]*b[1],
        a[2]*b[0] - a[0]*b[2],
        a[0]*b[1] - a[1]*b[0]
    ]

def hermite(P0, P1, T0, T1, t):
    h00 = 2*t**3 - 3*t**2 + 1
    h10 = t**3 - 2*t**2 + t
    h01 = -2*t**3 + 3*t**2
    h11 = t**3 - t**2

    return [
        h00*P0[i] + h10*T0[i] + h01*P1[i] + h11*T1[i]
        for i in range(3)
    ]

def hermite_tangent(P0, P1, T0, T1, t):
    dh00 = 6*t**2 - 6*t
    dh10 = 3*t**2 - 4*t + 1
    dh01 = -6*t**2 + 6*t
    dh11 = 3*t**2 - 2*t

    return [
        dh00*P0[i] + dh10*T0[i] + dh01*P1[i] + dh11*T1[i]
        for i in range(3)
    ]
class CanoCurvadoHermite:
    def __init__(self, P0, P1, T0, T1, raio, espessura,
                 n_curva=20, n_secao=16):
        self.vertices, self.triangulos = self.cano_malha(
            P0, P1, T0, T1, raio, espessura, n_curva, n_secao
        )

    @staticmethod
    def cano_malha(P0, P1, T0, T1, raio, espessura,
                   n_curva, n_secao):

        vertices = []
        triangulos = []

        for i in range(n_curva):
            t = i / (n_curva - 1)

            centro = hermite(P0, P1, T0, T1, t)
            tangente = normalize(hermite_tangent(P0, P1, T0, T1, t))

            ref = [0, 0, 1]
            if abs(sum(tangente[j]*ref[j] for j in range(3))) > 0.9:
                ref = [0, 1, 0]

            normal = normalize(cross(tangente, ref))
            binormal = cross(tangente, normal)

            for j in range(n_secao):
                ang = 2 * math.pi * j / n_secao
                cos_a = math.cos(ang)
                sin_a = math.sin(ang)

                # casca externa
                vertices.append([
                    centro[k] + raio * (cos_a * normal[k] + sin_a * binormal[k])
                    for k in range(3)
                ])

                # casca interna
                vertices.append([
                    centro[k] + (raio - espessura) * (cos_a * normal[k] + sin_a * binormal[k])
                    for k in range(3)
                ])

        for i in range(n_curva - 1):
            for j in range(n_secao):
                a = 2 * (i * n_secao + j)
                b = 2 * (i * n_secao + (j + 1) % n_secao)
                c = 2 * ((i + 1) * n_secao + j)
                d = 2 * ((i + 1) * n_secao + (j + 1) % n_secao)

                # parede externa
                triangulos += [[a, c, b], [b, c, d]]
                # parede interna
                triangulos += [[a+1, b+1, c+1], [b+1, d+1, c+1]]

        return vertices, triangulos

class Toro:
    def __init__(self, R, r, n_u=40, n_v=20):
        self.vertices, self.triangulos = self.gerar_malha(R, r, n_u, n_v)

    @staticmethod
    def gerar_malha(R, r, n_u, n_v):
        vertices = []
        triangulos = []

        # Geração dos vértices
        for i in range(n_u):
            u = 2 * math.pi * i / n_u
            cu, su = math.cos(u), math.sin(u)

            for j in range(n_v):
                v = 2 * math.pi * j / n_v
                cv, sv = math.cos(v), math.sin(v)

                x = (R + r * cv) * cu
                y = (R + r * cv) * su
                z = r * sv

                vertices.append([x, y, z])

        # Conectividade (triângulos)
        for i in range(n_u):
            i_next = (i + 1) % n_u
            for j in range(n_v):
                j_next = (j + 1) % n_v

                a = i * n_v + j
                b = i_next * n_v + j
                c = i_next * n_v + j_next
                d = i * n_v + j_next

                triangulos.append([a, b, c])
                triangulos.append([a, c, d])

        return vertices, triangulos

# import matplotlib.pyplot as plt
# from mpl_toolkits.mplot3d.art3d import Poly3DCollection
# import numpy as np

# def plotar_solido(vertices, triangulos, cor='orange'):
#     vertices = np.array(vertices)

#     fig = plt.figure(figsize=(7, 7))
#     ax = fig.add_subplot(111, projection='3d')

#     # Construção das faces triangulares
#     faces = [[vertices[i] for i in tri] for tri in triangulos]

#     mesh = Poly3DCollection(
#         faces,
#         facecolors=cor,
#         edgecolors='black',
#         linewidths=0.3,
#         alpha=0.9
#     )

#     ax.add_collection3d(mesh)

#     # --- AJUSTE CORRETO DOS LIMITES (crítico) ---
#     x, y, z = vertices[:, 0], vertices[:, 1], vertices[:, 2]

#     max_range = np.array([
#         x.max() - x.min(),
#         y.max() - y.min(),
#         z.max() - z.min()
#     ]).max() / 2.0

#     mid_x = (x.max() + x.min()) / 2.0
#     mid_y = (y.max() + y.min()) / 2.0
#     mid_z = (z.max() + z.min()) / 2.0

#     ax.set_xlim(mid_x - max_range, mid_x + max_range)
#     ax.set_ylim(mid_y - max_range, mid_y + max_range)
#     ax.set_zlim(mid_z - max_range, mid_z + max_range)

#     # Aspect ratio REALMENTE correto
#     ax.set_box_aspect([1, 1, 1])

#     ax.set_xlabel('X')
#     ax.set_ylabel('Y')
#     ax.set_zlabel('Z')

#     plt.tight_layout()
#     plt.show()

# lado = 1
# cubo = Cubo(lado)

# vertices = cubo.vertices
# triangulos = cubo.triangulos

# plotar_solido(cubo.vertices, cubo.triangulos, cor='lightblue')
# toro = Toro(
#     R=6,
#     r=3,
#     n_u=50,
#     n_v=25
# )

# plotar_solido(toro.vertices, toro.triangulos, cor='lightgreen')

# P0 = [0, 0, 0]
# P1 = [4, 4, 2]

# T0 = [4, 0, 0]
# T1 = [0, 4, 0]

# raio = 0.6
# espessura = 0.15

# cano = CanoCurvadoHermite(
#     P0, P1, T0, T1,
#     raio, espessura,
#     n_curva=25,
#     n_secao=20
# )

# plotar_solido(cano.vertices, cano.triangulos, cor='lightcoral')

# plotar_solido(
#     cano.vertices,
#     cano.triangulos,
#     cor='lightcoral'
# )