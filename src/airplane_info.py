class AirplaneInfo:
    def __init__(self, country: str, callsign: str, velocity: int, identification: str)->None:
        """Класс для работы с информацией о самолетах."""
        self.country = country
        self.callsign = callsign
        self.velocity = velocity
        self.identification = identification

    @staticmethod
    def get_list_aircraft(list_data) ->list:
        """В этом классе определить атрибуты: страна регистрации,
        позывной, скорость полета, высота полета"""
        aircrafts: list['AirplaneInfo'] = []
        if "states" in list_data:
            states = list_data["states"]
            for s in states:
                aircrafts.append(AirplaneInfo(s[2], s[1], s[9], s[0]))
        return aircrafts

    def to_dict(self) -> dict:
        """Класс для преобразования листа в словарь"""
        return {"country": self.country, "callsign": self.callsign, "velocity": self.velocity,
                "identification": self.identification}
