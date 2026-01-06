class TrafficSignalController:
    def __init__(self, min_time=10, max_time=60):
        self.min_time = min_time
        self.max_time = max_time

    def calculate_green_time(self, vehicle_count):
        """
        Adaptive Algorithm:
        Green Time = Base Time + (Factor * Vehicle Count)
        Clamped between min_time and max_time.
        """
        # Linear scaling: 2 seconds per vehicle
        calculated_time = self.min_time + (vehicle_count * 2)
        
        # Clamp value
        final_time = max(self.min_time, min(calculated_time, self.max_time))
        
        return int(final_time)
