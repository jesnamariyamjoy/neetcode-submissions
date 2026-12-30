class UndergroundSystem:
    def __init__(self):
        # id -> (stationName, checkInTime)
        self.check_ins: dict[int, tuple[str, int]] = {}
        # (startStation, endStation) -> [totalDuration, tripCount]
        self.route_stats: dict[tuple[str, str], list[int]] = {}

    def checkIn(self, id: int, stationName: str, t: int) -> None:
        self.check_ins[id] = (stationName, t)

    def checkOut(self, id: int, stationName: str, t: int) -> None:
        start_station, start_time = self.check_ins.pop(id)
        duration = t - start_time

        route = (start_station, stationName)
        if route not in self.route_stats:
            self.route_stats[route] = [0, 0]

        self.route_stats[route][0] += duration
        self.route_stats[route][1] += 1

    def getAverageTime(self, startStation: str, endStation: str) -> float:
        total_duration, count = self.route_stats[(startStation, endStation)]
        return total_duration / count