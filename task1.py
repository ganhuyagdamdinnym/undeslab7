from typing import *

class Passenger:
    def __init__(self, name: str, ticket_number: int, 
                 start_station: str, end_station: str, change_station: str) -> None:
        self.ticket_number: int = ticket_number
        self.start_station: str = start_station
        self.change_station: str = change_station
        self.end_station: str = end_station
        self.name: str = name

class Station:
    def __init__(self, name: str, passengers: set['Passenger']) -> None:
        self.name: str = name
        self.passengers: set['Passenger'] = passengers

    def arrive(self, arriving_passengers: set['Passenger']) -> None:
        self.passengers = self.passengers.union(arriving_passengers)

    def depart(self, train_station_names: list[str]) -> set['Passenger']:
        departing_passengers: set['Passenger'] = set()
        for passenger in self.passengers:
           if passenger.end_station == "unknow":
              print(f"  {passenger.name} hun huleej baina")
     
           elif passenger.end_station in train_station_names:
             departing_passengers.add(passenger)
       
           elif passenger.change_station in train_station_names:
              departing_passengers.add(passenger)
        self.passengers -= departing_passengers
        return departing_passengers

class Train:
    def __init__(self, identifier: str, stations: list['Station'], 
                 passengers: set['Passenger']) -> None:
        self.identifier: str = identifier
        self.stations: list['Station'] = stations
        self.passengers: set['Passenger'] = passengers

    def embark(self, departing_passengers: set['Passenger']) -> None:
        self.passengers = self.passengers.union(departing_passengers)

    def disembark(self) -> set['Passenger']:
        disembarking_passengers: set['Passenger'] = set()
        for passenger in self.passengers:
            if passenger.end_station == self.stations[0].name:
                disembarking_passengers.add(passenger)
            # Буудал солих буудалд хүрсэн → буух ёстой
            elif passenger.change_station == self.stations[0].name:
                print(f"  {passenger.name} buudal solihoor buulaa ({self.stations[0].name})")
                disembarking_passengers.add(passenger)
        self.passengers = self.passengers - disembarking_passengers
        return disembarking_passengers

    def move(self) -> None:
        if len(self.stations) == 0:
            return
        print(f"\n next station: {self.stations[0].name}")
        self.stop()

    def stop(self) -> None:
        print(f" <<{self.stations[0].name}>>")

        # Зорчигч буулгах
        arriving_passengers: set['Passenger'] = self.disembark()
        if arriving_passengers:
            print(" Буусан зорчигчид:")
            for p in arriving_passengers:
                print(f"     - {p.name} ({p.start_station} → {p.end_station})")
        else:
            print(" Буусан зорчигч байхгүй")

        self.stations[0].arrive(arriving_passengers)

        # Зорчигч суулгах
        departing_passengers: set['Passenger'] = self.stations[0].depart(self.get_station_names())
        if departing_passengers:
            print("Суусан зорчигчид:")
            for p in departing_passengers:
                print(f"     - {p.name} ({p.start_station} → {p.end_station})")
        else:
            print(" Суусан зорчигч байхгүй")

        self.embark(departing_passengers)
        self.print_passengers()

        if len(self.stations) > 0:
            self.move()
        else:
            print("\n Энэ галт тэрэг эцсийн буудалдаа хүрлээ!")

    def get_station_names(self) -> list[str]:
        self.stations.pop(0)
        station_names: list[str] = []
        for station in self.stations:
            station_names.append(station.name)
        return station_names

    def print_passengers(self) -> None:
        print("Passengers in train:")
        if self.passengers:
            for passenger in self.passengers:
                print(f"     - {passenger.name}")
        else:
            print("     (хоосон)")

if __name__ == "__main__":
    p1: Passenger = Passenger("Daimaa", 1, "Yesonzuil", "Taragt", "none")
    p2: Passenger = Passenger("Aagii",  2, "Hujirt",    "Taragt", "none")
    p3: Passenger = Passenger("Tergel", 3, "Taragt",    "Sant",   "none")
    p4: Passenger = Passenger("Bold",   4, "Yesonzuil", "BayanKhongor", "Taragt")
    p5:Passenger= Passenger("Bat",100,"BayanKhongor","unknow","none")

    s1: Station = Station("Yesonzuil",   {p1, p4})
    s2: Station = Station("Hujirt",      {p2})
    s3: Station = Station("Taragt",      {p3})
    s4: Station = Station("Sant",        set())
    s5: Station = Station("BayanKhongor", set())

    
    print("1-р галт тэрэг: S3 - Ovorkhangai")
    train1: Train = Train("S3 - Ovorkhangai", [s1, s2, s3, s4], set())
    train1.move()

    
    print(f"2-р галт тэрэг: BayanKhongor руу")

    train2: Train = Train("2nd Train to BayanKhongor", [s3, s5], set())
    train2.move()