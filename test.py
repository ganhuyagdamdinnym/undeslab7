from typing import *

class Passenger:
    def __init__(self, name: str, ticket_number: int, start_station: str, end_station: str) -> None:
        self.ticket_number: int = ticket_number
        self.start_station: str = start_station
        self.end_station: str = end_station
        self.name: str = name

class Station:
    def __init__(self, name: str, passengers: set['Passenger']) -> None:
        self.name: str = name
        self.passengers: set['Passenger'] = passengers

    def arrive(self, arriving_passengers: set['Passenger']) -> None:
        self.passengers = self.passengers.union(arriving_passengers)


    # suuh = buudalaas yavah
    def depart(self, train_station_names: list[str]) -> set['Passenger']:
        departing_passengers: set['Passenger'] = set()
        for passenger in self.passengers:
            if passenger.end_station in train_station_names:
                departing_passengers.add(passenger)
        self.passengers -= departing_passengers
        return departing_passengers

class Train:
    def __init__(self, identifier: str, stations: list['Station'], passengers: set['Passenger']) -> None:
        self.identifier: str = identifier
        self.stations: list['Station'] = stations
        self.passengers: set['Passenger'] = passengers
        print("test",passengers)

    def embark(self, departing_passengers: set['Passenger']) -> None:
        self.passengers = self.passengers.union(departing_passengers)

# //buuh
    def disembark(self) -> set['Passenger']:
        disembarking_passengers: set['Passenger'] = set()
        # print("passangers",self.passengers[0].name)
        for passenger in self.passengers:
            if passenger.end_station == self.stations[0].name:
                disembarking_passengers.add(passenger)
        self.passengers = self.passengers - disembarking_passengers
        return disembarking_passengers

    def move(self) -> None:
        print(f"Next Station: {self.stations[0].name}")
        self.stop()

    def stop(self) -> None:
        print(f"<<{self.stations[0].name}>>")

        arriving_passengers: set['Passenger'] = self.disembark()
        if arriving_passengers:
          print(" buusan zorchigchid:")
          for p in arriving_passengers:
            print(f"   - {p.name} ({p.start_station} → {p.end_station})")
        else:
           print(" buusan zorchigc baihgui")
        self.stations[0].arrive(arriving_passengers)


        
        departing_passengers: set['Passenger'] = self.stations[0].depart(self.get_station_names())
        if departing_passengers:
          print(" Suusan zorchigchi:")
          for p in departing_passengers:
            print(f"   - {p.name} ({p.start_station} → {p.end_station})")
        else:
          print(" Suusan zorchigc baihgui")

        self.embark(departing_passengers)

        
        self.print_passengers()

        if len(self.stations) > 0:
            self.move()
        else:
            print("This train terminates here. Please, everyone disembark!")

    def get_station_names(self) -> list[str]:
        self.stations.pop(0)
        station_names: list[str] = []
        for station in self.stations:
            station_names.append(station.name)
        return station_names

    def print_passengers(self) -> None:
        print("passengers in train")
        for passenger in self.passengers:
            print(passenger.name)

if __name__ == "__main__":
    p1: Passenger = Passenger("Daimaa", 1, "Yesonzuil", "Taragt")
    p2: Passenger = Passenger("Aagii", 2, "Hujirt", "Taragt")
    p3: Passenger = Passenger("Tergel", 3, "Taragt", "Sant")

    s1: Station = Station("Yesonzuil", {p1})
    s2: Station = Station("Hujirt", {p2})
    s3: Station = Station("Taragt", {p3})
    s4: Station = Station("Sant", set())

    train: Train = Train("S3 - Ovorkhangai", [s1, s2, s3, s4], set())
    train.move()