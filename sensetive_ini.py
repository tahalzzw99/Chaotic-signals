import numpy as np
import matplotlib.pyplot as plt

# Number of samples
N = 100
r = 4   # Chaotic region

# Two very close initial conditions
x1 = np.zeros(N)
x2 = np.zeros(N)

x1[0] = 0.40001
x2[0] = 0.40000  # Very small change

# Generate chaotic sequences
for i in range(N - 1):
    x1[i+1] = r * x1[i] * (1 - x1[i])
    x2[i+1] = r * x2[i] * (1 - x2[i])

# Plot chaotic signals
plt.figure(figsize=(10, 4))
plt.plot(x1, label="x₀ = 0.300000")
plt.plot(x2, '--', label="x₀ = 0.300001")
plt.title("Sensitivity to Initial Conditions in Chaotic System")
plt.xlabel("Iterations")
plt.ylabel("Amplitude")
plt.legend()
plt.grid()
plt.show()

# Plot difference
plt.figure(figsize=(10, 4))
plt.plot(np.abs(x1 - x2))
plt.title("Divergence Between Two Close Initial Conditions")
plt.xlabel("Iterations")
plt.ylabel("|x₁ - x₂|")
plt.grid()
plt.show()
