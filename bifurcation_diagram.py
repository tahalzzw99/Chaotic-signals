import numpy as np
import matplotlib.pyplot as plt

# Parameters
r_min = 0.0
r_max = 4.0
num_r = 4000
iterations = 1000
last = 100

# r values
r_values = np.linspace(r_min, r_max, num_r)

# Initial condition
x = 0.5 * np.ones(num_r)

plt.figure(figsize=(10, 6))

# Logistic map
for i in range(iterations):
    x = r_values * x * (1 - x)
    if i >= (iterations - last):
        plt.plot(r_values, x, ',k')

# Axis labels
plt.xlabel("Control Parameter r")
plt.ylabel("x")

# ✅ Show x-axis clearly
plt.xlim(0, 4)
plt.xticks(np.arange(0, 4.5, 0.5))   # عرض القيم من 0 إلى 4
plt.yticks(np.arange(0, 1.1, 0.2))

plt.title("Bifurcation Diagram of the Logistic Map")
plt.grid(True, alpha=0.3)
plt.show()
