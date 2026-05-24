from abc import ABC, abstractmethod
from typing import Any


class BaseAirplaneInfo(ABC):

    @staticmethod
    @abstractmethod
    def get_list_aircraft(list_data: dict) -> list:
        pass

    @abstractmethod
    def to_dict(self) -> dict:
        pass


class AirplaneInfo(BaseAirplaneInfo):
    __slots__ = ("country", "callsign", "velocity", "identification", "geo_altitude")

    def __init__(self, country: str, callsign: str, velocity: float, identification: str, geo_altitude: float) -> None:
        """Класс для работы с информацией о самолетах."""
        self.country: str = self._valid_str(country, "Не передано")
        self.callsign: str = self._valid_str(callsign, "Не передано")
        self.velocity: float = self._valid_float(velocity, 0)
        self.identification: str = self._valid_str(identification, "Не передано")
        self.geo_altitude: float = self._valid_float(geo_altitude, 0)

    def _valid_float(self, value: Any, default: float) -> float:
        if isinstance(value, float):
            return value
        return default

    def _valid_str(self, value: Any, default: str) -> str:
        if isinstance(value, str):
            return value
        return default

    def __ge__(self, other: Any) -> bool:
        if isinstance(other, AirplaneInfo):
            return self.geo_altitude >= other.geo_altitude
        raise ValueError("Не поддерживаемый тип данных")

    def __le__(self, other: Any) -> bool:
        if isinstance(other, AirplaneInfo):
            return self.velocity <= other.velocity
        raise ValueError("Не поддерживаемый тип данных")

    def __str__(self) -> str:
        return (
            f"AirplaneInfo({self.country}, {self.callsign}, {self.velocity}, "
            f"{self.identification}, {self.geo_altitude})"
        )

    @staticmethod
    def get_list_aircraft(list_data: dict) -> list["AirplaneInfo"]:
        """В этом классе определить атрибуты: страна регистрации,
        позывной, скорость полета, высота полета"""
        aircrafts: list["AirplaneInfo"] = []
        if "states" in list_data:
            states = list_data["states"]
            for s in states:
                aircrafts.append(AirplaneInfo(s[2], s[1], s[9], s[0], s[13]))
        return aircrafts

    def to_dict(self) -> dict:
        """Класс для преобразования листа в словарь"""
        return {
            "country": self.country,
            "callsign": self.callsign,
            "velocity": self.velocity,
            "identification": self.identification,
        }
