import numpy as np
import matplotlib.pyplot as plt

# Number of samples
N = 200
t = np.linspace(0, 1, N)

# 1️⃣ Periodic Signal (Sine Wave)
periodic_signal = np.sin(2 * np.pi * 10 * t)

# 2️⃣ Random Signal
random_signal = np.random.uniform(-1, 1, N)

# 3️⃣ Chaotic Signal (Logistic Map)
r = 4.0
chaotic_signal = np.zeros(N)
chaotic_signal[0] = 0.3

for i in range(N-1):
    chaotic_signal[i+1] = r * chaotic_signal[i] * (1 - chaotic_signal[i])

# Plotting
plt.figure(figsize=(10, 6))

plt.subplot(3, 1, 1)
plt.plot(periodic_signal)
plt.title("Periodic Signal (Repeating and Predictable)")
plt.ylabel("Amplitude")
plt.grid()

plt.subplot(3, 1, 2)
plt.plot(random_signal)
plt.title("Random Signal (Completely Unpredictable)")
plt.ylabel("Amplitude")
plt.grid()

plt.subplot(3, 1, 3)
plt.plot(chaotic_signal)
plt.title("Chaotic Signal (Deterministic but Unpredictable)")
plt.xlabel("Samples")
plt.ylabel("Amplitude")
plt.grid()

plt.tight_layout()
plt.show()
