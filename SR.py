import numpy as np
from pysr import PySRRegressor
import matplotlib.pyplot as plt
import sympy
import time

mu_map = np.loadtxt("mu_15849_25119.txt")
mu_map = mu_map / np.max(mu_map)

plt.imshow(mu_map)
plt.show()


plt.plot(np.sum(mu_map,0))
plt.yscale("log")
plt.show()


def func(E, theta):
    x1 = theta
    x0 = E
    return np.sin(0.0035110617/(x0 + np.exp(x0) - 1*0.22192897))/(np.exp((x1 + 2.2407482)**x1) - 1*1.1661277)



E0 = [0.001]
for i in range(220):
    E0.append(E0[-1] * 1.088)
E0 = np.array(E0)

# print(E0)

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
# print(E)
# print(E / E0)
# time.sleep(100)


mu_map = mu_map / norm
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



print(E)
E = E[27:180]
mu_map = mu_map[:,27:180]

print(E)

plt.imshow(mu_map)
plt.show()






x_coords = E
y_coords = np.arange(90) * np.pi / 180.0

X_grid, Y_grid = np.meshgrid(x_coords, y_coords)

X_flat = X_grid.ravel()
Y_flat = Y_grid.ravel()
Z_flat = mu_map.ravel()


X_flat_n = (X_flat - X_flat.mean()) / X_flat.std()
Y_flat_n = (Y_flat - Y_flat.mean()) / Y_flat.std()
X_input = np.column_stack([X_flat_n, Y_flat_n])



# model = PySRRegressor(
#     populations=16,
#     # ^ Assuming we have 4 cores, this means 2 populations per core, so one is always running.
#     population_size=27,
#     # ^ Slightly larger populations, for greater diversity.
#     ncycles_per_iteration=5000,
#     # ^ Generations between migrations.

#     niterations=10000000, 
#     binary_operators=["+", "^", "*", "-", "/"],
#     unary_operators=["cos", "sin", "exp"],
#     maxsize=30,            
#     maxdepth=10,           
#     weight_optimize=0.001,
#     nested_constraints={
#     "sin": {"sin": 0},
#     "cos": {"cos": 0},
#     "exp": {"exp": 0},
#     },
#     parsimony=8e-7,
#     constraints={"^": (-1, 3)},
#     # complexity_of_variables=2,
#     #extra_sympy_mappings={"sec": lambda x: sympy.cos(x)**-1},
#     progress=True,
# )

# model.fit(X_input, Z_flat)

# print(model.sympy())






# x_coords = np.arange(0.01,10,0.01)

map1 = np.zeros((x_coords.shape[0], y_coords.shape[0]))

for i in range(x_coords.shape[0]):
    for j in range(y_coords.shape[0]):
        map1[i][j] = func((x_coords[i] -  X_flat.mean()) /  X_flat.std(), (y_coords[j] - Y_flat.mean()) / Y_flat.std())

map1 = map1.T

plt.imshow(map1)
plt.show()

plt.plot(np.sum(map1,0))
plt.show()

plt.imshow(np.abs(map1 - mu_map))
plt.show()

print(np.sum(np.abs(map1 - mu_map)))
print(np.max(np.abs(map1 - mu_map)))