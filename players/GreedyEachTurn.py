from typing import Dict, Tuple, Optional, Any, List
from numbers import Integral
from pyrat import Player, Maze, GameState, Action

class GreedyEachTurn(Player):
    """
    A player implementing a greedy algorithm that recalculates the nearest cheese at every turn.
    The player uses Dijkstra's algorithm to find the shortest path to the closest cheese,
    considering a heuristic for future turns.
    """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        """
        Initialize the player and set up necessary attributes.
        
        Args:
            *args: Additional positional arguments for the parent class.
            **kwargs: Additional keyword arguments for the parent class.
        """
        super().__init__(*args, **kwargs)
        self.cheese: List[int] = []  # List to store the positions of cheeses.

    def preprocessing(self, maze: Maze, game_state: GameState) -> None:
        """
        Preprocess the game state to initialize the list of cheese positions.

        Args:
            maze (Maze): The maze object representing the labyrinth structure.
            game_state (GameState): The initial state of the game.
        """
        self.cheese = set(game_state.cheese)

    def turn(self, maze: Maze, game_state: GameState) -> Action:
        """
        Determine the player's action for the current turn by targeting the closest cheese.

        Args:
            maze (Maze): The maze object representing the labyrinth structure.
            game_state (GameState): The current state of the game.

        Returns:
            Action: The action the player will take during this turn.
        """
        # Current position of the player
        current_position = game_state.player_locations[self.name]

        # If no cheese is left, do nothing
        if not game_state.cheese:
            return Action.NOTHING

        # Compute distances to all positions in the maze
        distances, predecessors = self.dijkstra(maze, current_position)

        # Select the closest cheese using a heuristic for future planning
        next_cheese = min(
            game_state.cheese,
            key=lambda cheese: distances[cheese] + self.heuristic(cheese, game_state.cheese, distances)
        )

        # Determine the path to the selected cheese
        path_to_cheese = self.find_the_route(predecessors, next_cheese, current_position)

        # Compute the next move (first step on the path)
        next_move = maze.locations_to_action(current_position, path_to_cheese[1])

        # Update the cheese list if the selected cheese has been eaten
        if next_cheese not in game_state.cheese:
            game_state.cheese.remove(next_cheese)

        return next_move

    def heuristic(self, current_cheese: int, remaining_cheeses: set, distances: Dict[int, int]) -> float:
        """
        Estimate the cost of collecting the remaining cheeses after reaching the current one.

        Args:
            current_cheese (int): The cheese currently being targeted.
            remaining_cheeses (set): The set of remaining cheese positions.
            distances (Dict[int, int]): The distances from the current position to all positions.

        Returns:
            float: The average distance to the remaining cheeses (heuristic value).
        """
        if len(remaining_cheeses) <= 1:
            return 0  # No additional cost if there's only one cheese left.

        # Compute the total distance to all other cheeses
        total_distance = sum(
            distances[cheese] for cheese in remaining_cheeses if cheese != current_cheese
        )
        avg_distance = total_distance / max(len(remaining_cheeses) - 1, 1)

        return avg_distance

    def dijkstra(self, maze: Maze, start_vertex: int) -> Tuple[Dict[int, int], Dict[int, Optional[int]]]:
        """
        Perform Dijkstra's algorithm to calculate the shortest paths from the start vertex.

        Args:
            maze (Maze): The maze object representing the labyrinth structure.
            start_vertex (int): The starting position of the player.

        Returns:
            Tuple[Dict[int, int], Dict[int, Optional[int]]]:
                - distances: Shortest distances from the start vertex to all other vertices.
                - parents: Predecessors in the shortest path tree.
        """
        # Initialize distances and predecessors
        distances = {start_vertex: 0}
        parents = {start_vertex: None}
        visited = set()
        unvisited = set(maze.vertices)

        while unvisited:
            # Select the unvisited vertex with the smallest distance
            current = min(unvisited, key=lambda cell: distances.get(cell, float('inf')))
            unvisited.remove(current)
            visited.add(current)

            # Update distances for neighbors of the current vertex
            for neighbor in maze.get_neighbors(current):
                if neighbor in visited:
                    continue
                new_distance = distances[current] + maze.get_weight(current, neighbor)
                if new_distance < distances.get(neighbor, float('inf')):
                    distances[neighbor] = new_distance
                    parents[neighbor] = current

        return distances, parents

    def find_the_route(self, predecessors: Dict[int, Optional[int]], target_vertex: int, start_vertex: int) -> List[int]:
        """
        Reconstruct the shortest path from the start vertex to the target vertex.

        Args:
            predecessors (Dict[int, Optional[int]]): Predecessors in the shortest path tree.
            target_vertex (int): The destination position (cheese location).
            start_vertex (int): The starting position of the player.

        Returns:
            List[int]: The sequence of vertices in the shortest path from start to target.
        """
        route = []
        current_vertex = target_vertex

        # Backtrack from the target vertex to the start vertex using predecessors
        while current_vertex is not None:
            route.append(current_vertex)
            current_vertex = predecessors[current_vertex]

        # Reverse the path to get it in the correct order
        route.reverse()
        return route

