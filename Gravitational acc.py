#Gravitational acc

#pseudo-code: i will first do the calculations using a for loop and print statements.
#then i will implement using classes as asked. i will ad docstrings and typehints.
#i will also add a method for calculating the uncertainty of g. 

import numpy as np

def g(L: float, T: float) -> float:
    """Calculates gravitational acceleration
    
    Args:
        L (float): length of pendulum wire
        T (float): period og pendulum swing
    
    Returns:
        float: estimate of gravitaitonal acceleration
    
    Raises:
        None    
    
    Example:
        g(0.5, 1.42)
        >>>>> 9.789331879676014
    
    """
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
        """Initializes experiment
        
        Args:
            label (str): name for experiment
            length (float): length of pendulum
            periods (list[float]): measurements of periods
        
        Returns:
            None
        
        Raises:
            None
        
        Example:
            experiment_A = PendulumExperiment("Experiment A", 0.5, [1.42, 1.41, 1.43])
            >>>>>

        """
        self.label = label
        self.length = length 
        self.periods = periods

    def add_measurement(self, measurement: float) -> None:
        """Adds a measurement of period
        
        Args: 
            measurement (float): measurement of period
        
        Returns:
            None
        
        Raises:
            None
        
        Example:
            experiment_A.add_measurement(1.5)
            >>>>>
        
        """
        self.periods.append(measurement)

    def mean_period(self) -> float:
        """Calculates mean period
        
        Args:
            None
        
        Returns:
            float: mean period
        
        Raises:
            None
        
        Example:
            Experiment_f.mean_period()
            >>>>> 1.43
        
        """
        return np.mean(self.periods)

    def estimate_gravity(self) -> float:
        """Calculates gravitational acceleration 
        
        Args:
            None
        
        Returns:
            float: calculation of gravitational acceleration
        
        Raises:
            None    
        
        Example:
            experiment_f.estimate_gravity()
            >>> 9.78
        
        """
        return 4*np.pi**2*self.length / self.mean_period()**2

    def estimate_uncertainty(self) -> float:
        """Estimates uncertainty on g using standard error propagation
        
        Args:
            None    
        
        Returns:
            float: estimation on uncertainty on g

        Raises:
            None
        
        Example:
        experiment_f.estimate_gravity()
        >>> 0.02

        """
        return (8*np.pi**2*self.length/self.mean_period()**3)*(np.std(self.periods, ddof=1) / np.sqrt(len(self.periods)))

    def print_summary(self) -> None:
        """Prints summary of experiment; label, length, mean period, g and its uncertainty
        
        Args:
            None
        
        Returns:
            None
        
        Raises:
            None
        
        Example:
            experiment_A.print_summary()
            >>> Label: Experiment A
                Length: 0.5
                Mean period: 1.42
                g=9.789331879676014 +- 0.0796038506467259
        
        """
        print(f"Label: {self.label}")
        print(f"Length: {self.length}")
        print(f"Mean period: {self.mean_period()}")
        print(f" g={self.estimate_gravity()} +- {self.estimate_uncertainty()}")

experiment_A = PendulumExperiment(labels[0], lengths[0], periods[0])
experiment_B = PendulumExperiment(labels[1], lengths[1], periods[1])
experiment_C = PendulumExperiment(labels[2], lengths[2], periods[2])

experiment_A.print_summary()
experiment_B.print_summary()
experiment_C.print_summary()




    


