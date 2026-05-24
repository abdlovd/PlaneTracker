from abc import ABC, abstractmethod

import requests


class RequestAPI(ABC):
    """Абстрактный класс для работы с API сервисов"""

    @abstractmethod
    def get_aeroplanes(self, country: str) -> None:
        pass


class Aircraft(RequestAPI):
    """Класс подключает к API и получает географические координаты
    стран и информацию о самолетах, находящихся в воздушном пространстве этих стран."""

    def __init__(self) -> None:
        self.openstreetmap_url = "https://nominatim.openstreetmap.org/search"
        self.opensky_url = "https://opensky-network.org/api/states/all?"
        self.aeroplanes = None

    def get_aeroplanes(self, country: str) -> None:
        """Получить географические координаты стран"""
        # Headers с user-agent - обязательный параметр при запросе к nominatim.openstreetmap.
        # Вы можете использовать любое название вместо test-app/1.0, например просто test-app.
        headers_nominatim = {
            "User-Agent": "test-app/1.0",
        }

        # Указываем параметры: в каком формате возвращать данные и максимальную длину списка стран в ответе.
        params_nominatim: dict = {
            "country": country,
            "format": "json",
            "limit": 1,
        }

        response = requests.get(url=self.openstreetmap_url, params=params_nominatim, headers=headers_nominatim)

        data = response.json()
        if len(data) == 0:
            raise ValueError("Нет такой страны, умник")

        # Пример ответа от nominatim.openstreetmap можно посмотреть в задании курсовой.
        geo_coordinates = data[0].get("boundingbox")
        """Получить информацию о самолетах"""

        # Параметры для фильтрации самолетов по их географическим координатам.
        params = {
            "lamin": geo_coordinates[0],
            "lamax": geo_coordinates[1],
            "lomin": geo_coordinates[2],
            "lomax": geo_coordinates[3],
        }

        response = requests.get(url=self.opensky_url, params=params)

        # Пример ответа от opensky-network можно посмотреть в задании курсовой.
        self.aeroplanes = response.json()
