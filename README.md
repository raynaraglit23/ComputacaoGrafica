# Computação Gráfica

A seguir está uma explicação **estruturada, técnica e didática**, adequada para ser utilizada diretamente (ou com mínima adaptação) no `README.md` do seu projeto. O texto está alinhado com os **conceitos formais de Computação Gráfica** normalmente cobrados em disciplinas de CG.

---

# 📐 Projeto de Modelagem e Composição de Sólidos 3D

Este projeto implementa a **modelagem geométrica**, **transformação espacial** e **composição de cenas** de sólidos tridimensionais utilizando Python e `matplotlib`, respeitando os conceitos fundamentais de Computação Gráfica.

A arquitetura do código foi organizada em três módulos principais:

* `solidos.py` — **modelagem geométrica dos sólidos**
* `scene.py` — **sistema de coordenadas do mundo e composição da cena**
* `main.py` — **visualização e renderização da cena**

Cada módulo possui uma responsabilidade clara, conforme descrito a seguir.

---

## 1️⃣ Arquivo `solidos.py` — Modelagem Geométrica

### 🎯 Objetivo

Este arquivo é responsável **exclusivamente pela construção dos sólidos em seu sistema de coordenadas local**, sem qualquer preocupação com posicionamento global, visualização ou cena.

Cada sólido é definido por:

* uma lista de **vértices** (`vertices`)
* uma lista de **triângulos** (`triangulos`)

Essa abordagem segue o modelo clássico de **malha poligonal triangulada**, amplamente utilizado em pipelines gráficos.

---

### 🔹 1.1 Cubo

O cubo é modelado a partir de um único parâmetro: o comprimento do lado.

```python
cubo = Cubo(lado)
```

#### Construção:

* Os vértices são definidos no primeiro octante do espaço (`x ≥ 0, y ≥ 0, z ≥ 0`)
* Cada face quadrada é decomposta em **dois triângulos**
* O cubo possui:

  * 8 vértices
  * 12 triângulos (2 por face)

#### Conceito envolvido:

> **Modelagem por malha poligonal** e **triangulação de superfícies**

---

### 🔹 1.2 Toro

O toro é definido por dois raios:

* `R`: raio externo (do centro do toro até o centro do tubo)
* `r`: raio interno (raio do tubo)

```python
toro = Toro(R, r, n_u, n_v)
```

#### Parametrização:

O toro é descrito por duas variáveis angulares:

* `u` → percorre o anel principal
* `v` → percorre a seção circular do tubo

Equações paramétricas:

```
x = (R + r cos(v)) cos(u)
y = (R + r cos(v)) sin(u)
z = r sin(v)
```

#### Conceitos envolvidos:

* **Superfícies paramétricas**
* **Discretização da superfície**
* **Conectividade topológica da malha**

---

### 🔹 1.3 Cano Curvado com Hermite

O cano é um sólido oco cuja trajetória central é definida por uma **curva de Hermite cúbica**.

```python
cano = CanoCurvadoHermite(P0, P1, T0, T1, raio, espessura)
```

#### Etapas de construção:

1. Avaliação da curva de Hermite (`P(t)`)
2. Cálculo do vetor tangente
3. Construção de um sistema local (normal e binormal)
4. Geração de duas circunferências:

   * externa
   * interna (para representar a espessura)
5. Conexão das seções sucessivas por triângulos

#### Conceitos envolvidos:

* **Curvas paramétricas**
* **Referenciais móveis (Frenet-like frame)**
* **Modelagem de sólidos com espessura**

---

## 2️⃣ Arquivo `scene.py` — Sistema de Coordenadas do Mundo

### 🎯 Objetivo

O arquivo `scene.py` define **como os sólidos locais são posicionados no espaço global**, compondo uma cena 3D coerente, sem interseções.

Nenhum sólido é redefinido aqui — apenas **transformado**.

---

### 🔹 2.1 Transformações Geométricas

Cada objeto sofre, nesta ordem:

1. **Escala**
2. **Rotação em Z**
3. **Translação**

```python
v' = T · R · S · v
```

Essa ordem é fundamental e segue o pipeline clássico de CG.

---

### 🔹 2.2 Método `aplicar_transformacoes`

Responsável por converter vértices do **sistema local** para o **sistema do mundo**.

```python
self.aplicar_transformacoes(obj, escala, rotacao_z, translacao)
```

Cada vértice é:

* escalado
* rotacionado
* deslocado no espaço

---

### 🔹 2.3 Composição da Cena

No método `setup_scene`, os objetos são:

* instanciados
* transformados
* posicionados de forma que:

  * não haja sobreposição
  * respeitem os limites do espaço

Todos os objetos são armazenados em:

```python
self.objetos = [(vertices, triangulos), ...]
```

#### Conceito envolvido:

> **Sistema de coordenadas do mundo** e **composição de cena**

---

## 3️⃣ Arquivo `main.py` — Visualização e Renderização

### 🎯 Objetivo

Este arquivo é responsável **exclusivamente pela visualização**, utilizando a API gráfica (`matplotlib`).

Nenhuma geometria é criada ou alterada aqui.

---

### 🔹 3.1 Plotagem de um sólido

```python
plotar(vertices, triangulos, cor)
```

O processo consiste em:

1. Construção das faces triangulares (`Poly3DCollection`)
2. Ajuste automático dos limites do gráfico
3. Garantia de proporção correta (`set_box_aspect([1,1,1])`)

---

### 🔹 3.2 União dos objetos da cena

Para plotar todos os sólidos em uma única cena:

```python
unir_objetos(scene.objetos)
```

Esse método:

* concatena os vértices
* ajusta os índices dos triângulos
* cria uma única malha global

#### Conceito envolvido:

> **Indexação de malhas e fusão de geometria**

---

### 🔹 3.3 Fluxo final da aplicação

1. Os sólidos são modelados localmente (`solidos.py`)
2. A cena é composta (`scene.py`)
3. Os objetos são:

   * visualizados individualmente
   * visualizados em conjunto (`main.py`)

---

## 📌 Conclusão

Este projeto implementa, de forma clara e modular:

* Modelagem geométrica por malhas triangulares
* Curvas e superfícies paramétricas
* Transformações geométricas em 3D
* Composição de cenas em coordenadas do mundo
* Visualização tridimensional com proporções corretas

A separação entre **modelagem**, **cena** e **visualização** reflete boas práticas em Computação Gráfica e torna o código extensível, legível e conceitualmente consistente.

