"""
This file defines the Exhaustive player for the PyRat game.
It provides methods to compute paths using Dijkstra's algorithm and solve TSP-like problems in a maze.
"""

from typing import List, Tuple, Dict, Any
from itertools import permutations
import heapq as hp
from pyrat import Player, Maze, GameState, Action


class Exhaustive(Player):
    """
    An exhaustive player for PyRat that computes optimal paths to collect all cheeses.
    """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        """
        Initializes the player with default attributes.

        Args:
            args: Positional arguments passed to the parent class.
            kwargs: Keyword arguments passed to the parent class.
        """
        super().__init__(*args, **kwargs)
        self.actions = []
        print("Constructor initialized.")

    def preprocessing(self, maze: Maze, game_state: GameState) -> None:
        """
        Prepares the player by computing the optimal path to collect all cheeses.

        Args:
            maze: The maze in which the game is played.
            game_state: The current state of the game.
        """
        print("Preprocessing phase started.")
        start_position = game_state.player_locations[self.name]
        cheeses = game_state.cheese
        vertices_list = self.tsp_path(maze, start_position, cheeses)
        self.actions = maze.locations_to_actions(vertices_list)

    def turn(self, maze: Maze, game_state: GameState) -> Action:
        """
        Executes a turn by returning the next action.

        Args:
            maze: The maze in which the game is played.
            game_state: The current state of the game.

        Returns:
            An action chosen from the Action enumeration.
        """
        print(f"Turn {game_state.turn} executed.")
        if self.actions:
            return self.actions.pop(0)
        return Action.STAY

    def postprocessing(self, maze: Maze, game_state: GameState, stats: Dict[str, Any]) -> None:
        """
        Finalizes the player's state after the game ends.

        Args:
            maze: The maze in which the game was played.
            game_state: The final state of the game.
            stats: Statistics collected during the game.
        """
        print("Postprocessing phase completed.")

    @staticmethod
    def traversal_dijkstra(maze: Maze, start: int, end: int) -> Tuple[List[int], int]:
        """
        Computes the shortest path between two points using Dijkstra's algorithm.

        Args:
            maze: The maze containing weights and connections.
            start: The starting point.
            end: The ending point.

        Returns:
            A tuple of the shortest path (list of vertices) and the path's length.
        """
        min_heap = []
        hp.heappush(min_heap, (0, start))
        visited = set()
        parent = {start: None}
        distance = {start: 0}

        while min_heap:
            d, current = hp.heappop(min_heap)
            if current == end:
                break
            if current in visited:
                continue
            visited.add(current)

            for neighbor in maze.get_neighbors(current):
                new_d = d + maze.get_weight(current, neighbor)
                if neighbor not in distance or new_d < distance[neighbor]:
                    distance[neighbor] = new_d
                    hp.heappush(min_heap, (new_d, neighbor))
                    parent[neighbor] = current

        path = []
        current = end
        while current is not None:
            path.append(current)
            current = parent.get(current)
        path.reverse()

        return path, distance.get(end, float("inf"))

    def tsp_path(self, maze: Maze, start: int, cheeses: List[int]) -> List[int]:
        """
        Computes the shortest path that visits all cheeses using permutations.

        Args:
            maze: The maze containing weights and connections.
            start: The starting point.
            cheeses: A list of cheese locations.

        Returns:
            The optimal path visiting all cheeses.
        """
        best_path = []
        best_length = float("inf")

        for permutation in permutations(cheeses):
            path = [start]
            total_length = 0
            prev_location = start

            for next_location in permutation:
                sub_path, length = self.traversal_dijkstra(maze, prev_location, next_location)
                path.extend(sub_path[1:])
                total_length += length
                prev_location = next_location

            if total_length < best_length:
                best_path = path
                best_length = total_length

        return best_path
