#####################################################################################################################################################
######################################################################## INFO #######################################################################
#####################################################################################################################################################

"""
    This file contains useful elements to define a particular player.
    In order to use this player, you need to instanciate it and add it to a game.
    Please refer to example games to see how to do it properly.
"""

#####################################################################################################################################################
###################################################################### IMPORTS ######################################################################
#####################################################################################################################################################

from typing import Dict, Tuple, Optional, Any, List
from numbers import Integral
from pyrat import Player, Maze, GameState, Action


class Greedy(Player):
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        """
        Initializes the player and its attributes, including a list of precomputed actions.

        Arguments:
            * self: Reference to the current object.
            * args: Positional arguments passed to the parent constructor.
            * kwargs: Keyword arguments passed to the parent constructor.

        Output:
            A new instance of the HeuristicGreedyPlayer class.
        """
        super().__init__(*args, **kwargs)
        self.actions: List[Integral] = []  # List of actions computed from the heuristic path.
        self.cheese = []


        print("Constructor")  # Indicate initialization phase.


    def preprocessing(self, maze: Maze, game_state: GameState) -> None:
        """
        Precomputes a path to collect all cheeses using a heuristic-based greedy approach.
        This is called once at the beginning of the game.

        Arguments:
            * self: Reference to the current object.
            * maze: An object representing the maze.
            * game_state: An object representing the state of the game.

        Output:
            None.
        """
        print("Preprocessing")  # Indicate preprocessing phase.

        # Initialize the list of cheese locations and start position
        all_cheeses = set(game_state.cheese)
        current_position = game_state.player_locations[self.name]

        self.actions = []

        while all_cheeses:
            # Compute distances to all cheeses from the current position
            distances, predecessors = self.dijkstra(maze, current_position)

            # Choose the next cheese using a heuristic:
            # Minimize the distance to the nearest cheese
            # Include an estimate for the remaining path (average distance between cheeses)
            next_cheese = min(
                all_cheeses,
                key=lambda cheese: distances[cheese]
                + self.heuristic(cheese, all_cheeses, distances))

            # Add the path to the chosen cheese
            self.actions.extend(self.find_the_route(predecessors, next_cheese, current_position)[1:])

            # Update the current position and remove the cheese from the set
            current_position = next_cheese
            all_cheeses.remove(next_cheese)

        self.cheese = game_state.cheese


    def heuristic(self, current_cheese: int, remaining_cheeses: set, distances: Dict[int, int]) -> float:
        """
        A heuristic to estimate the cost of completing the path after reaching the current cheese.

        Arguments:
            * self: Reference to the current object.
            * current_cheese: The current cheese being evaluated.
            * remaining_cheeses: The set of remaining cheeses.
            * distances: Dictionary of distances from the current cheese to other vertices.

        Output:
            An estimated cost to complete the path after the current cheese.
        """
        if len(remaining_cheeses) <= 1:
            return 0  # No remaining cheeses, no further cost.

        # Estimate by averaging distances between the remaining cheeses
        
        total_distance = sum(distances[cheese] for cheese in remaining_cheeses if cheese != current_cheese)
        avg_distance = total_distance / max(len(remaining_cheeses) - 1, 1)

        return avg_distance


    def turn(self, maze: Maze, game_state: GameState) -> Action:
        """
        Determines the player's action at the current turn by following the precomputed heuristic path.

        Arguments:
            * self: Reference to the current object.
            * maze: An object representing the maze.
            * game_state: An object representing the state of the game.

        Output:
            An action to perform (e.g., move in a specific direction).
        """
        if len(self.actions) > 0:
            action = maze.locations_to_action(game_state.player_locations[self.name], self.actions[0])
            self.actions.pop(0)
        else:
            action = Action.STAY
        return action


    def dijkstra(self, maze: Maze, start_vertex: int) -> Tuple[Dict[int, int], Dict[int, Optional[int]]]:
        """
        This method performs a Dijkstra traversal of the maze.
        It returns the distances and parents dictionary for path reconstruction.
        In:
            * self:   Reference to the current object.
            * maze:   The maze to traverse.
            * start:  The starting cell of the traversal.
        Out:
            * distances: The dictionary of distances from the start vertex.
            * parents: The dictionary of parents for path reconstruction.
        """
        distances = {start_vertex: 0}
        parents = {start_vertex: None}
        visited = set()
        unvisited = set(maze.vertices)

        while unvisited:
            current = min(unvisited, key=lambda cell: distances.get(cell, float('inf')))
            unvisited.remove(current)
            visited.add(current)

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
        Reconstructs the path from the start vertex to the target vertex using the predecessors dictionary.

        Arguments:
            * self: Reference to the current object.
            * predecessors: Dictionary of predecessors for each vertex.
            * target_vertex: The target vertex for the path.
            * start_vertex: The starting vertex for the path.

        Output:
            A list of vertices representing the path, starting from the start vertex to the target vertex.
        """
        route = []
        current_vertex = target_vertex

        while current_vertex is not None:
            route.append(current_vertex)
            current_vertex = predecessors[current_vertex]

        route.reverse()  # Reverse the path to start from the starting vertex
        return route

