import numpy as np
import skfuzzy as fuzz

temp = np.linspace(0, 40, 100)
speed = np.linspace(0, 100, 100)

temp_high = fuzz.trapmf(temp, [25, 30, 40, 40])
speed_fast = fuzz.trapmf(speed, [50, 70, 100, 100])

temp_val = 32
temp_level = fuzz.interp_membership(temp, temp_high, temp_val)

fan_activation = np.fmin(temp_level, 1)

print("Temperature", temp_val, "-> Fan activation strength:", temp_level)
