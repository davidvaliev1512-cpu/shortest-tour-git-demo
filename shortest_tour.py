from itertools import permutations
from math import dist


def shortest_tour(points):
    """Return the shortest closed route and its length for a small map."""
    if not points:
        return (), 0.0

    start, *stops = points

    def route_length(route):
        return sum(dist(points[a], points[b]) for a, b in zip(route, route[1:]))

    routes = ((start, *order, start) for order in permutations(stops))
    best_route = min(routes, key=route_length)
    return best_route, route_length(best_route)


if __name__ == "__main__":
    points = {"A": (0, 0), "B": (3, 0), "C": (3, 4), "D": (0, 4)}
    route, length = shortest_tour(points)
    print(f"Route: {' -> '.join(route)}")
    print(f"Distance: {length:.2f}")
