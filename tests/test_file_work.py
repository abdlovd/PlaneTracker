import os

import pytest

from config import BASE_DIR
from src.airplane_info import AirplaneInfo
from src.file_work import FileWork


def test_file_work():
    files = FileWork(filename="test.json")
    test_list = [AirplaneInfo(country="c", callsign="b", velocity=10.9, identification="d", geo_altitude=8.77)]
    files.add(test_list)
    assert files.data[0].get("country") == "c"
    files.delete(test_list[0])
    assert files.data == []
    FileWork(filename="test.json")
    os.remove(f"{BASE_DIR}/data/test.json")
    assert os.path.exists(f"{BASE_DIR}/data/test.json") == False
    with pytest.raises(ValueError):
        FileWork(filename="")
