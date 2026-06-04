import os
import random
from locust import HttpUser, task, between, events

API_KEY = os.getenv("OWM_API_KEY", "КЛЮЧ")

CITIES = [
    "London", "Moscow", "Yekaterinburg", "Tokyo", "New York",
    "Paris", "Berlin", "Madrid", "Rome", "Sydney",
    "Beijing", "Mumbai", "Cairo", "Toronto", "Dubai",
]


class WeatherApiUser(HttpUser):
    wait_time = between(1, 3)

    @task(3)
    def get_current_weather(self):
        city = random.choice(CITIES)
        with self.client.get(
            "/data/2.5/weather",
            params={"q": city, "appid": API_KEY, "units": "metric"},
            name="/weather (current)",
            catch_response=True
        ) as response:
            if response.status_code == 200:
                data = response.json()
                if "main" in data and "temp" in data["main"]:
                    response.success()
                else:
                    response.failure("Неверная структура ответа")
            else:
                response.failure(f"Статус {response.status_code}")

    @task(2)
    def get_forecast(self):
        city = random.choice(CITIES)
        with self.client.get(
            "/data/2.5/forecast",
            params={"q": city, "appid": API_KEY, "units": "metric"},
            name="/forecast (5 days)",
            catch_response=True
        ) as response:
            if response.status_code == 200:
                response.success()
            else:
                response.failure(f"Статус {response.status_code}")

    @task(1)
    def get_weather_by_coords(self):
        lat = round(random.uniform(-60, 60), 4)
        lon = round(random.uniform(-180, 180), 4)
        with self.client.get(
            "/data/2.5/weather",
            params={"lat": lat, "lon": lon, "appid": API_KEY, "units": "metric"},
            name="/weather (by coords)",
            catch_response=True
        ) as response:
            if response.status_code == 200:
                response.success()
            else:
                response.failure(f"Статус {response.status_code}")


@events.test_start.add_listener
def on_test_start(environment, **kwargs):
    print(f"Нагрузочный тест запущен. Хост: {environment.host}")


@events.test_stop.add_listener
def on_test_stop(environment, **kwargs):
    stats = environment.stats.total
    print(f"Всего запросов: {stats.num_requests}")
    print(f"Ошибок: {stats.num_failures}")
    print(f"Средний response time: {stats.avg_response_time:.0f} мс")
    print(f"p95: {stats.get_response_time_percentile(0.95):.0f} мс")
    print(f"RPS: {stats.total_rps:.2f}")