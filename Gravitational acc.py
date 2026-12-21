#Gravitational acc

import numpy as np

def g(L, T):
    return 4*np.pi**2*L / T**2

lengths = [0.5, 1.0, 1.5] #[m]

periods = [[1.42, 1.41, 1.43], [2.01, 2.03, 2.00], [2.46, 2.45, 2.48]] #[s]

labels = ["Experiment A", "Experiment B", "Experiment C"]

for i in range(len(lengths)):
    print(f"{labels[i]}, length: {lengths[i]}, "
    f"mean period: {np.mean(periods[i])}, "
    f"estimated g: {g(lengths[i], np.mean(periods[i]))} +- "
    f"{(8*np.pi**2*lengths[i]/np.mean(periods[i])**3)*(np.std(periods[i], ddof=1) / np.sqrt(len(periods[i])))}") 

class PendulumExperiment:

    def __init__(self, label: str, length: float, periods: list[float]) -> None:
        self.label = label
        self.length = length 
        self.periods = periods

    def add_measurement(self, measurement: float) -> None:
        self.periods.append(measurement)

    def mean_period(self):
        return np.mean(self.periods)


    


    


