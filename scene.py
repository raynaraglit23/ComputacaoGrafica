# scene.py
import math
import copy
from solidos import Cubo, Toro, CanoCurvadoHermite

class Scene:
    def __init__(self):
        self.objetos = []
        self.setup_scene()

    def aplicar_transformacoes(self, obj, escala, rotacao_z, translacao):
        verts = []
        cos_t = math.cos(rotacao_z)
        sin_t = math.sin(rotacao_z)

        for v in obj.vertices:
            # escala
            x = v[0] * escala[0]
            y = v[1] * escala[1]
            z = v[2] * escala[2]

            # rotação Z
            x_r = x * cos_t - y * sin_t
            y_r = x * sin_t + y * cos_t

            # translação
            verts.append([
                x_r + translacao[0],
                y_r + translacao[1],
                z   + translacao[2]
            ])

        return verts, obj.triangulos

    def setup_scene(self):
        cubo = Cubo(1)
        toro = Toro(1.2, 0.4)
        cano = CanoCurvadoHermite(
            P0=[0, 0, 0],
            P1=[2, 2, 1],
            T0=[2, 0, 0],
            T1=[0, 2, 0],
            raio=0.3,
            espessura=0.1
        )

        self.objetos.append(
            self.aplicar_transformacoes(cubo, (2,2,2), 0, (-3, 0, 0))
        )

        self.objetos.append(
            self.aplicar_transformacoes(toro, (1.5,1.5,1.5), 0, (4,0,0))
        )
        self.objetos.append(
            self.aplicar_transformacoes(cano, (2,2,2), 0, (0,4,0))
        )
