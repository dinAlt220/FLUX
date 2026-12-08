import numpy as np
import matplotlib.pyplot as plt

def spect(E, theta):

    A = 18000
    B = 1.265
    alpha = -3.915
    beta = 1.165
    
    return A * (E + B)**alpha * E**beta * np.sin(theta) * np.cos(theta)



mu_3_15 = np.loadtxt("mu_3_15.txt")
mu_15_25 = np.loadtxt("mu_15_25.txt")
mu_25_40 = np.loadtxt("mu_25_40.txt")
mu_40_63 = np.loadtxt("mu_40_63.txt")
mu_63_100 = np.loadtxt("mu_63_100.txt")
mu_100_158 = np.loadtxt("mu_100_158.txt")
mu_158_251 = np.loadtxt("mu_158_251.txt")
mu_251_398 = np.loadtxt("mu_251_398.txt")
mu_398_631 = np.loadtxt("mu_398_631.txt")
mu_631_1000 = np.loadtxt("mu_631_1000.txt")
mu_1000_1585 = np.loadtxt("mu_1000_1585.txt")
mu_1585_2512 = np.loadtxt("mu_1585_2512.txt")
mu_2512_3982 = np.loadtxt("mu_2512_3982.txt")
mu_3982_6310 = np.loadtxt("mu_3982_6310.txt")
mu_6310_10000 = np.loadtxt("mu_6310_10000.txt")
mu_10000_15849 = np.loadtxt("mu_10000_15849.txt")
mu_15849_25119 = np.loadtxt("mu_15849_25119.txt")
mu_25119_39811 = np.loadtxt("mu_25119_39811.txt")
mu_39811_63096 = np.loadtxt("mu_39811_63096.txt")
mu_63096_100000 = np.loadtxt("mu_63096_100000.txt")

DATA = [mu_3_15, mu_15_25, mu_25_40, mu_40_63, mu_63_100, mu_100_158, 
		mu_158_251, mu_251_398, mu_398_631, mu_631_1000, mu_1000_1585, 
		mu_1585_2512, mu_2512_3982, mu_3982_6310, mu_6310_10000, mu_10000_15849, 
		mu_15849_25119, mu_25119_39811, mu_39811_63096, mu_63096_100000]

dx = 1.0

E1 = np.arange(0, 15.0 + dx, dx)
E2 = np.arange(15, 25.0 + dx, dx)
E3 = np.arange(25, 40.0 + dx, dx)
E4 = np.arange(40, 63.0 + dx, dx)
E5 = np.arange(63, 100.0 + dx, dx)
E6 = np.arange(100, 158.0 + dx, dx)
E7 = np.arange(158, 251.0 + dx, dx)
E8 = np.arange(251, 398.0 + dx, dx)
E9 = np.arange(398, 631.0 + dx, dx)
E10= np.arange(631, 1000.0 + dx, dx)
E11 = np.arange(1000, 1585.0 + dx, dx)
E12 = np.arange(1585, 2512.0 + dx, dx)
E13 = np.arange(2512, 3982.0 + dx, dx)
E14 = np.arange(3982, 6310.0 + dx, dx)
E15 = np.arange(6310, 10000.0 + dx, dx)
E16 = np.arange(10000, 15849.0 + dx, dx)
E17 = np.arange(15849, 25119.0 + dx, dx)
E18 = np.arange(25119, 39811.0 + dx, dx)
E19 = np.arange(39811, 63096.0 + dx, dx)
E20 = np.arange(63096, 100000.0, dx)

E = [E1, E2, E3, E4, E5, E6, E7, E8, E9, E10, E11, E12, E13, E14, E15, E16, E17, E18, E19, E20]

norm = []

for energies in E:

	I2 = 0.0

	I = []

	for t in range(90):
		# print(t)
		I1 = 0.0
		theta = t * np.pi / 180.0
		for i in range(len(energies) - 1):
			I1 = I1 + 0.5 * (spect(energies[i], theta) + spect(energies[i+1], theta)) * dx
		I.append(I1)

	for i in range(89):
		I2 = I2 + 0.5 * (I[i] + I[i+1]) * 1.0 * np.pi / 180.0

	N = I2 * 2 * np.pi * 60
	print(N)
	norm.append(N)

norm = np.array(norm)
print(norm)
print(np.sum(norm))