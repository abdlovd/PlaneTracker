from src.airplane_info import AirplaneInfo
from src.file_work import FileWork
from src.request_api import Aircraft

files = FileWork(filename="test.json")
api = Aircraft()


if __name__ == '__main__':
    api.get_aeroplanes('Canada')
    list_aircraft = AirplaneInfo.get_list_aircraft(api.aeroplanes)
    files.add(list_aircraft)
