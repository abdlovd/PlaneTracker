import json
import os
from abc import ABC, abstractmethod

from config import BASE_DIR
from src.airplane_info import AirplaneInfo


class BaseFileWork(ABC):

    @abstractmethod
    def read(self) -> None:
        pass

    @abstractmethod
    def add(self, data: list[AirplaneInfo]) -> None:
        pass

    @abstractmethod
    def write(self) -> None:
        pass

    @abstractmethod
    def delete(self, airplane_info: AirplaneInfo) -> None:
        pass


class FileWork(BaseFileWork):
    """Абстрактный класс, который добавляет информацию о самолете в файл,
    получает данные из файла по указанным
    критериям и удаляет информацию о самолетах."""

    __slots__ = ("filename", "data")

    def __init__(self, filename: str) -> None:
        self.filename: str = self._valid_file_name(filename)
        self.data: list[dict] = []
        self.read()

    def _valid_file_name(self, filename: str) -> str:
        if isinstance(filename, str) and len(filename) > 0:
            file_name = os.path.join(BASE_DIR, "data", filename)
            return file_name
        raise ValueError("Filename is not correct")

    def read(self) -> None:
        """получает данные из файла по указанным критериям"""
        if os.path.exists(self.filename):
            with open(self.filename, encoding="utf-8") as f:
                self.data = json.load(f)
        else:
            self.data = []

    def add(self, data: list[AirplaneInfo]) -> None:
        """добавляет информацию о самолете в файл"""
        for airplane_info in data:
            dict_data = airplane_info.to_dict()
            if dict_data not in self.data:
                self.data.append(dict_data)
        self.write()

    def write(self) -> None:
        """записывает данные в файл"""
        with open(self.filename, "w", encoding="utf-8") as f:
            json.dump(self.data, f, ensure_ascii=False, indent=4)

    def delete(self, airplane_info: AirplaneInfo) -> None:
        """удаляет информацию о самолетах"""
        self.data.remove(airplane_info.to_dict())
        self.write()
