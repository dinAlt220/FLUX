import numpy as np
from pysr import PySRRegressor
import matplotlib.pyplot as plt
import sympy
import time

mu_map = np.loadtxt("DATA.txt")
mu_map = mu_map / np.max(mu_map)

plt.imshow(mu_map)
plt.show()


plt.plot(np.sum(mu_map,1))
# plt.yscale("log")
plt.show()


def func(E, theta):
    x1 = theta
    # x0 = np.log(E / 0.0001) / np.log(1.088) - 27.5
    x0 = E
    # print(x0)
    # return np.sin((1.6033 - x1) ** (x1 + 2.3468)) / ((((0.87161 ** (x0 - 42.974)) + (((1.5906 - x1) ** 1.6033) / (0.86002 ** (x0 - 42.188)))) * 0.042173) + 0.94431)
    return (((((271.61 / ((11.852 ** (x1 * x1)) + x0)) / (x0 + ((x1 * 4.7123) + 30.123))) - 8.4861e-06) ** 1.8262) * (((0.17214 ** (x1 ** 11.852)) ** 7.2369e-06) * 0.17214)) * (np.sin((x1 ** 1.0025) * 1.4557) + 0.013126)
    



E0 = [0.001]
for i in range(220):
    E0.append(E0[-1] * 1.088)
E0 = np.array(E0)


E_c = E0[:-1] * np.sqrt(1.088)

print(E_c)

E1 = []
for i in range(E0.shape[0] - 1):
    E1.append(E0[i+1] - E0[i])
E1.append(E1[-1])
E1 = np.array(E1)

norm = E1 / E1[0]




E2 = [0.001]
for i in range(E1.shape[0]-1):
    E2.append(E0[i] + 0.5 * E1[i])
E2 = np.array(E2)

E3 = []
for i in range(E2.shape[0] - 1):
    E3.append(E2[i+1] - E2[i])
E3.append(E3[-1])
E3 = np.array(E3)

E = E2 + 0.5 * E3

# print(E0)
print(E)
# print(E / E0)
# time.sleep(100)


# print(norm)
mu_map = mu_map / norm #!!!!!!YES!!!!

mu_map = mu_map / np.max(mu_map)


# mu_map1 = mu_map / norm
# mu_map1 = mu_map1 / np.max(mu_map1)

# mu_map2 = mu_map / E
# mu_map2 = mu_map2 / np.max(mu_map2)

# plt.imshow(mu_map1 / mu_map2)
# plt.colorbar()
# plt.show()


plt.imshow(mu_map)
plt.show()

plt.plot(np.sum(mu_map,0))
plt.yscale("log")
plt.show()



# print(E)
E = E[27:165]
mu_map = mu_map[:,27:165]

# print(E)

plt.imshow(mu_map)
plt.show()

plt.plot(np.sum(mu_map,1))
plt.show()





# x_coords = np.arange(E.shape[0])
x_coords = E
y_coords = np.arange(90) * np.pi / 180.0

X_grid, Y_grid = np.meshgrid(x_coords, y_coords)

X_flat = X_grid.ravel()
Y_flat = Y_grid.ravel()
Z_flat = mu_map.ravel()


# X_flat_n = (X_flat - X_flat.mean()) / X_flat.std()
# Y_flat_n = (Y_flat - Y_flat.mean()) / Y_flat.std()
X_input = np.column_stack([X_flat, Y_flat])


model = PySRRegressor(
    populations=16,
    # ^ Assuming we have 4 cores, this means 2 populations per core, so one is always running.
    population_size=50,
    # ^ Slightly larger populations, for greater diversity.
    ncycles_per_iteration=5000,
    # ^ Generations between migrations.

    niterations=10000000, 
    binary_operators=["+", "^", "*", "-", "/"],
    unary_operators=["log", "cos", "sin", "exp"],
    maxsize=40,            
    maxdepth=10,           
    weight_optimize=0.001,
    nested_constraints={
    "sin": {"sin": 0},
    "cos": {"cos": 0},
    "exp": {"exp": 0},
    "log": {"log": 0},
    },
    parsimony=8e-7,
    constraints={"^": (-1, 4)},
    # complexity_of_variables=2,
    #extra_sympy_mappings={"sec": lambda x: sympy.cos(x)**-1},
    progress=True,
    elementwise_loss="""
    function relative_loss(prediction, target, weight)
        return weight * abs(prediction - target) / (abs(target) + 1e-8)
    end
    """
)

# n_theta, n_E = mu_map.shape
# w_E = norm[27:165] / norm[27:165].mean()
# weights0 = np.outer(np.ones(n_theta), w_E).ravel()


# model.fit(X_input, Z_flat, weights=weights0)

# print(model.sympy())









x_coords = np.arange(0.1,1000,0.1)

map1 = np.zeros((x_coords.shape[0], y_coords.shape[0]))

for i in range(x_coords.shape[0]):
    for j in range(y_coords.shape[0]):
        map1[i][j] = func(x_coords[i], y_coords[j])

map1 = map1.T

plt.imshow(map1)
plt.show()

plt.plot(x_coords, np.sum(map1,0))


plt.plot(E, np.sum(mu_map,0))


# def spect(E, theta):

#   secas = 1 / np.cos(theta)
#   a = 18.0 / (E * np.cos(theta) + 145)
#   b = (E + 2.7 * secas)**-2.7
#   c = (E + 5.0) / (E + 5 * secas)
#   return a * b * c * np.sin(theta) * np.cos(theta)




# E = np.arange(1,1000,0.01)

# I2 = 0.0

# I = []

# for e in range(E.shape[0]):
#   I1 = 0.0
#   for t in range(85):
#     theta1 = t * np.pi / 180.0
#     theta2 = (t + 1) * np.pi / 180.0
#     I1 = I1 + 0.5 * (spect(E[e], theta1) + spect(E[e], theta2)) * 1 * np.pi / 180.0
#   I.append(I1)

# I = np.array(I)



# plt.plot(E, I * np.max(np.sum(map1,0)) / np.max(I) )


plt.grid(True)
plt.xlabel("Eneregy [GeV]")
plt.ylabel("Intensity [a.u.]")
plt.yscale("log")
plt.xscale("log")
plt.show()



# plt.show()




plt.plot(np.sum(map1,1))

mu_map = np.loadtxt("DATA.txt")
plt.plot(np.sum(mu_map,1) * (np.max(np.sum(map1,1)) / np.max(np.sum(mu_map,1))))

plt.grid(True)
plt.xlabel("Zenith angle [deg]")
plt.ylabel("Intensity [a.u.]")

plt.show()




# plt.imshow(np.abs(map1 - mu_map))
# plt.show()

# print(np.sum(np.abs(map1 - mu_map)))
# print(np.max(np.abs(map1 - mu_map)))





