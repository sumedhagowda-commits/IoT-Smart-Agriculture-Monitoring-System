class IrrigationController:

    SOIL_THRESHOLD = 30

    def check_pump_status(self, soil):

        if soil < self.SOIL_THRESHOLD:
            return "ON"

        return "OFF"