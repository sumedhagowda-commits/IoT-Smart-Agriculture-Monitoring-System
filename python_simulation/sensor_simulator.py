import random

class SensorSimulator:

    def generate_data(self):

        return {
            "soil_moisture": random.randint(10, 100),
            "temperature": random.randint(18, 45),
            "humidity": random.randint(30, 90),
            "light_intensity": random.randint(100, 1000),
            "water_level": random.randint(10, 100)
        }