import os
import random
from locust import HttpUser, task, constant_pacing

API_KEY = os.getenv("OWM_API_KEY", "КЛЮЧ")

CITIES = ["London", "Moscow", "Tokyo", "New York", "Paris"]


class StressUser(HttpUser):
    wait_time = constant_pacing(1)

    @task
    def hammer_api(self):
        city = random.choice(CITIES)
        self.client.get(
            "/data/2.5/weather",
            params={"q": city, "appid": API_KEY, "units": "metric"},
            name="/weather (stress)"
        )