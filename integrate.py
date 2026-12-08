# 7500 muons / [m2 * min] - 414300 protons / [m2 * min]


import numpy as np
import matplotlib.pyplot as plt

def spect(E, theta):

    A = 18000
    B = 1.265
    alpha = -3.915
    beta = 1.165
    
    return A * (E + B)**alpha * E**beta * np.sin(theta) * np.cos(theta)


E = np.arange(15, 25.0, 1)


# plt.plot(E, spect(E))
# # plt.xscale("log")
# plt.yscale("log")
# plt.show()


I2 = 0.0

I = []

for t in range(90):
	print(t)
	I1 = 0.0
	theta = t * np.pi / 180.0
	for i in range(E.shape[0] - 1):
		I1 = I1 + 0.5 * (spect(E[i], theta) + spect(E[i+1], theta)) * 1
	I.append(I1)

for i in range(89):
	I2 = I2 + 0.5 * (I[i] + I[i+1]) * 1.0 * np.pi / 180.0

print(I2 * 2 * np.pi * 60)


# print(I1)
# print(I2)
# print(I1 / I2)
