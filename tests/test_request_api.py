from unittest.mock import Mock, patch

import pytest

from src.request_api import Aircraft


@patch("requests.get")
def test_class_aircraft(mock):
    country = "Canada"
    api = Aircraft()
    mock.return_value.json.return_value = [{"boundingbox": [0, 1, 2, 3]}]
    api.get_aeroplanes(country)
    assert api.aeroplanes == [{"boundingbox": [0, 1, 2, 3]}]

    mock.return_value.json.return_value = []
    with pytest.raises(ValueError):
        api.get_aeroplanes(country)
