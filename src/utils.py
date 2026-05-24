from src.airplane_info import AirplaneInfo


def filter_aeroplanes(aeroplanes: list[AirplaneInfo], filter_words: list[str]) -> list[AirplaneInfo]:
    filtered_word = [x for x in aeroplanes for j in filter_words if j.lower() in x.country.lower()]
    return filtered_word


def get_aeroplanes_by_altitude(aeroplanes: list[AirplaneInfo], altitude_range: str) -> list[AirplaneInfo]:
    try:
        altitude_number = altitude_range.replace(" ", "")
        altitude_ = altitude_number.split("-")
        altitude_start = float(altitude_[0])
        altitude_end = float(altitude_[1])
        result = filter(lambda x: altitude_start <= x.geo_altitude <= altitude_end, aeroplanes)
        return list(result)
    except Exception as e:
        print(e)
        print("Неправильно указан диапазон")
        return []


def sort_aeroplanes(ranged_aeroplanes: list[AirplaneInfo]) -> list[AirplaneInfo]:
    if len(ranged_aeroplanes) > 0:
        return sorted(ranged_aeroplanes, key=lambda x: x.geo_altitude, reverse=True)
    return []


def get_top_aeroplanes(sorted_aeroplanes: list[AirplaneInfo], top_n: int) -> list[AirplaneInfo]:
    if top_n <= 0:
        print("Выведется только топ 5! Сори")
        top_n = 5
    if len(sorted_aeroplanes) > top_n:
        return sorted_aeroplanes[:top_n]
    return sorted_aeroplanes


def print_aeroplanes(top_aeroplanes: list[AirplaneInfo]) -> None:
    if len(top_aeroplanes) == 0:
        print("Список самолетов пуст")
    for aeroplane in top_aeroplanes:
        print(f"Country: {aeroplane.country}")
        print(f"Altitude: {aeroplane.geo_altitude}")
        print(f"Callsign: {aeroplane.callsign}")
        print(f"Velocity: {aeroplane.velocity}")
        print(f"Identification: {aeroplane.identification}")
