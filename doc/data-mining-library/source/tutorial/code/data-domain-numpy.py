import jinfubrain
import numpy as np

size = jinfubrain.data.DiscreteVariable("size", ["small", "big"])
height = jinfubrain.data.ContinuousVariable("height")
shape = jinfubrain.data.DiscreteVariable("shape", ["circle", "square", "oval"])
speed = jinfubrain.data.ContinuousVariable("speed")

domain = jinfubrain.data.Domain([size, height, shape], speed)

X = np.array([[1, 3.4, 0], [0, 2.7, 2], [1, 1.4, 1]])
Y = np.array([42.0, 52.2, 13.4])

data = jinfubrain.data.Table(domain, X, Y)
print(data)
