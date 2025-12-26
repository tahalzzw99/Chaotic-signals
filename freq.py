import numpy as np
import matplotlib.pyplot as plt

# Parameters
N = 1000
r = 4.0
x = np.zeros(N)
x[0] = 0.3

# Generate Chaotic Signal
for i in range(N-1):
    x[i+1] = r * x[i] * (1 - x[i])

# Remove DC component
x = x - np.mean(x)

# FFT
X = np.fft.fft(x)
X_mag = np.abs(X)**2 / N

# Frequency axis
fs = 1
f = np.arange(N) * fs / N

# Time domain plot
plt.figure()
plt.plot(x)
plt.title("Chaotic Signal using Logistic Map")
plt.xlabel("Samples")
plt.ylabel("Amplitude")
plt.grid()

# Broadband spectrum plot
plt.figure()
plt.plot(f[:N//2], 10*np.log10(X_mag[:N//2]))
plt.title("Broadband Spectrum of Chaotic Signal")
plt.xlabel("Normalized Frequency")
plt.ylabel("Power Spectrum (dB)")
plt.grid()
plt.show()
