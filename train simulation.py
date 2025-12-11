import heapq

# stations
stations = ["Station A", "Station B", "Station C", "Station D", "Station E"]

# Adjacency matrix represent travel times between stations (in minutes)
# 0 indicates no direct connection
graph = [
    [0, 5, 0, 0, 7],  # Station A
    [5, 0, 3, 0, 0],  # Station B
    [0, 3, 0, 4, 0],  # Station C
    [0, 0, 4, 0, 6],  # Station D
    [7, 0, 0, 6, 0]   # Station E
]

# Dijkstra's to find shortest path
def dijkstra(graph, start, end):
    n = len(graph) 
    distances = [float('inf')] * n
    previous = [None] * n
    distances[start] = 0
    queue = [(0, start)]

    while queue:
        current_distance, current_station = heapq.heappop(queue)

        if current_distance > distances[current_station]:
            continue

        for neighbor in range(n):
            if graph[current_station][neighbor] != 0:
                distance = graph[current_station][neighbor]
                new_distance = current_distance + distance
                if new_distance < distances[neighbor]:
                    distances[neighbor] = new_distance
                    previous[neighbor] = current_station
                    heapq.heappush(queue, (new_distance, neighbor))

    # Restore path
    path = []
    current = end
    while current is not None:
        path.insert(0, stations[current])
        current = previous[current]

    return path, distances[end]

# Simulation: user chooses start and end stations
print("Stations:", ", ".join(stations))
start_station = int(input("Enter the number of the start station (0-4): "))
end_station = int(input("Enter the number of the end station (0-4): "))

path, travel_time = dijkstra(graph, start_station, end_station)
print(f"Shortest path: {' -> '.join(path)}")
print(f"Total travel time: {travel_time} minutes")
