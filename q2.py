import sys
import numpy as np

print("Paste UIUC data (J CT CP eta). Press Ctrl+D (Linux/Mac) or Ctrl+Z + Enter (Windows) when done:\n")

J_data = []
CT_data = []
CP_data = []

# Read table from terminal
for line in sys.stdin:
    parts = line.split()
    if len(parts) >= 3:
        J_data.append(float(parts[0]))
        CT_data.append(float(parts[1]))
        CP_data.append(float(parts[2]))

J_data = np.array(J_data)
CT_data = np.array(CT_data)
CP_data = np.array(CP_data)

# Inputs from user
rpm = float(input("Enter RPM: "))
diameter_inch = float(input("Enter propeller diameter (inches): "))
V = float(input("Enter flight speed (m/s): "))

# Constants
rho = 1.225
D = diameter_inch * 0.0254
n = rpm / 60

# Compute advance ratio
J = V / (n * D)

# Find closest J in dataset
index = np.argmin(abs(J_data - J))

CT = CT_data[index]
CP = CP_data[index]

# Compute thrust
T = CT * rho * (n**2) * (D**4)

# Compute power
P = CP * rho * (n**3) * (D**5)

# Compute torque
Q = P / (2 * np.pi * n)

print("\nResults")
print("-------")
print(f"Calculated J: {J:.3f}")
print(f"Closest J in table: {J_data[index]}")
print(f"CT: {CT}")
print(f"CP: {CP}")
print(f"Thrust: {T:.3f} N")
print(f"Torque: {Q:.4f} Nm")