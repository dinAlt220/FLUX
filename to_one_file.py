import numpy as np
import matplotlib.pyplot as plt

def spect(E, theta):

    A = 18000
    B = 1.265
    alpha = -3.915
    beta = 1.165
    
    return A * (E + B)**alpha * E**beta * np.sin(theta) * np.cos(theta)


# 3_15: 1000000
# 15_25: 200000
# 25_40: 200000
# 40_63: 200000
# 63_100: 200000
# 100_158: 100000
# 158_251: 100000
# 251_398: 50000
# 398_631: 50000
# 631_1000: 18000
# 1000_1585: 18000
# 1585_2512: 12000
# 2512_3982: 8000
# 3982_6310: 6000
# 6310_10000: 4000
# 10000_15849: 2000
# 15849_25119: 1000
# 25119_39811: 700
# 39811_63096: 400
# 63096_100000: 200

counts = np.array([200000, 200000, 200000, 200000, 100000, 100000, 50000, 50000, 18000, 18000, 12000, 8000, 6000, 4000, 2000, 1000, 700, 400])

# mu_3_15 = np.loadtxt("mu_3_15.txt")
mu_15_25 = np.loadtxt("DATA/mu_15_25.txt")
mu_25_40 = np.loadtxt("DATA/mu_25_40.txt")
mu_40_63 = np.loadtxt("DATA/mu_40_63.txt")
mu_63_100 = np.loadtxt("DATA/mu_63_100.txt")
mu_100_158 = np.loadtxt("DATA/mu_100_158.txt")
mu_158_251 = np.loadtxt("DATA/mu_158_251.txt")
mu_251_398 = np.loadtxt("DATA/mu_251_398.txt")
mu_398_631 = np.loadtxt("DATA/mu_398_631.txt")
mu_631_1000 = np.loadtxt("DATA/mu_631_1000.txt")
mu_1000_1585 = np.loadtxt("DATA/mu_1000_1585.txt")
mu_1585_2512 = np.loadtxt("DATA/mu_1585_2512.txt")
mu_2512_3982 = np.loadtxt("DATA/mu_2512_3982.txt")
mu_3982_6310 = np.loadtxt("DATA/mu_3982_6310.txt")
mu_6310_10000 = np.loadtxt("DATA/mu_6310_10000.txt")
mu_10000_15849 = np.loadtxt("DATA/mu_10000_15849.txt")
mu_15849_25119 = np.loadtxt("DATA/mu_15849_25119.txt")
mu_25119_39811 = np.loadtxt("DATA/mu_25119_39811.txt")
mu_39811_63096 = np.loadtxt("DATA/mu_39811_63096.txt")
# mu_63096_100000 = np.loadtxt("mu_63096_100000.txt")

DATA = [mu_15_25, mu_25_40, mu_40_63, mu_63_100, mu_100_158, 
		mu_158_251, mu_251_398, mu_398_631, mu_631_1000, mu_1000_1585, 
		mu_1585_2512, mu_2512_3982, mu_3982_6310, mu_6310_10000, mu_10000_15849, 
		mu_15849_25119, mu_25119_39811, mu_39811_63096]

dx = 1.0

# E1 = np.arange(0, 15.0 + dx, dx)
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
# E20 = np.arange(63096, 100000.0, dx)

E = [E2, E3, E4, E5, E6, E7, E8, E9, E10, E11, E12, E13, E14, E15, E16, E17, E18, E19]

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
norm = norm / np.max(norm)
print(norm)

norm = norm / counts

norm = norm / np.max(norm)

print(norm)

MAPS = np.zeros((DATA[0].shape[0], DATA[0].shape[1]))

for i in range(norm.shape[0]):
	MAPS = MAPS + DATA[i] * norm[i]

# MAPS = DATA[0]


MAPS = MAPS / np.max(MAPS)



plt.imshow(MAPS)
plt.colorbar()
plt.show()

b = np.sum(MAPS, 1)

plt.plot(b)
plt.show()


def spect(E, theta):

	secas = 1 / np.cos(theta)
	a = 18.0 / (E * np.cos(theta) + 145)
	b = (E + 2.7 * secas)**-2.7
	c = (E + 5.0) / (E + 5 * secas)
	return a * b * c * np.sin(theta) * np.cos(theta)


E = np.arange(0, 10000.0, 1)

I2 = 0.0

I = []

for t in range(90):
	print(t)
	I1 = 0.0
	theta = t * np.pi / 180.0
	for i in range(E.shape[0] - 1):
		I1 = I1 + 0.5 * (spect(E[i], theta) + spect(E[i+1], theta)) * 1
	I.append(I1)

I = np.array(I)


a = I
b = np.sum(MAPS, 1)

plt.plot(a * np.max(b[20:40] / a[20:40]))

plt.plot(b)
plt.show()

with open("DATA.txt", "w") as file:
	for i in range(MAPS.shape[0]):
		for j in range(MAPS.shape[1]):
			file.write("{}\t".format(MAPS[i][j]))
		file.write("\n")