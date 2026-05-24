import pytest

from src.airplane_info import AirplaneInfo


def test_class_airplane_info():
    test_info = AirplaneInfo(country=10, callsign="b", velocity="k", identification="d", geo_altitude=9.99)
    assert test_info.country == "Не передано"
    test_info1 = AirplaneInfo(country="x", callsign="b", velocity=9.9, identification="d", geo_altitude=1.99)
    assert test_info >= test_info1
    with pytest.raises(ValueError):
        s = test_info1 >= 99.9

    assert test_info1 <= test_info1
    with pytest.raises(ValueError):
        f = test_info1 <= 10.2

    test_dict = {"states": [["s", "d", "d", 3, 4, 5, 6, 7, 8, 99.9, 10, 11, 12, 13.4]]}
    result: list[AirplaneInfo] = test_info1.get_list_aircraft(test_dict)
    assert result[0].country == "d"
    assert str(test_info) == "AirplaneInfo(Не передано, b, 0, d, 9.99)"
