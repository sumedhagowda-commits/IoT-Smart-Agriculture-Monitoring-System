class AlertManager:

    def generate_alerts(
            self,
            soil,
            temperature,
            water_level):

        alerts = []

        if soil < 30:
            alerts.append(
                "LOW SOIL MOISTURE"
            )

        if temperature > 38:
            alerts.append(
                "HIGH TEMPERATURE"
            )

        if water_level < 20:
            alerts.append(
                "LOW WATER LEVEL"
            )

        return alerts