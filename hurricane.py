import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from fitting_functions import *
data = np.loadtxt("Rafael.csv", delimiter=",", dtype=str)
pressure = data[1:,1]
pressures = [float(i) for i in pressure]
print(pressures)
wind_speed = data[1:,2]
wind_speeds =[float(i) for i in wind_speed]
print(wind_speeds)
assert convert_pressure(5)==500
assert round(convert_velocity(150))==77
convpressures = [convert_pressure(i) for i in pressure]
print(convpressures)
convspeeds = [convert_velocity(i) for i in wind_speeds]
print(convspeeds)

time = np.linspace(0, 168,29)

hurricane = [i for i in data[1:,3]]
sns.scatterplot(x=time, y=convspeeds, hue = hurricane)
plt.xlabel("Time (hours)")
plt.ylabel("Windspeed (m/s)")
plt.show()
sns.scatterplot(x=time, y=convpressures, hue = hurricane)
plt.xlabel("Time (hours)")
plt.ylabel("Pressure (pascals)")
plt.show()
