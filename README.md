# PyRat 

<PyRat is a maze game where a hungry rat must collect all the pieces of cheese scattered across a labyrinth.  
The project is designed to experiment with pathfinding and decision-making algorithms, starting with a **greedy approach**.>



# Objectives

<- Implement and test a **greedy algorithm** (nearest cheese first).  

- Compare greedy behavior with more advanced strategies.  

- Understand the trade-off: greedy is fast and simple, but may not lead to the shortest overall route.>



# Why PyRat?

<- Fun and visual way to learn **graph algorithms**.  

- Perfect as a toy problem for algorithm experiments or AI courses. > 



# Players

<We implemented three greedy algorithms for player behavior:

- **Greedy**: This algorithm makes the best decision at each turn based on the current state of the game, without considering future consequences.
  
- **GreedyEachTurn**: Similar to the Greedy algorithm, but it reevaluates the best move at each individual turn, considering only the immediate next state.
  
- **GreedyEachCheese**: This algorithm makes decisions based on each piece of cheese it collects, reevaluating its position every time it collects cheese.>



# Games

<Game scripts are designed to simulate environments where players interact with various obstacles and objectives. Some parameters of the games were modified to test different strategies:

- **Modified Parameters**: For example, the game board size was increased to test the efficiency of search algorithms on larger terrains. We also modified the speed at which the cheeses disappear to observe how players react to dynamic changes in the game.
  
- **Purpose of the Scripts**: Game scripts provide an interface and simulation environment for players. Each game is designed to implement a specific logic, such as cheese collection while avoiding obstacles. >



# Unit tests

<Unit tests are crucial to ensure that each function and component of the project works as expected. Our tests cover the following aspects:

- **Testing Player Strategies**: We wrote tests to verify that player strategies like `Greedy` work correctly. These tests check whether the player makes the right choices based on the game rules.
  
- **Error Cases**: Some tests check error cases, such as invalid inputs (e.g., coordinates outside the game board or non-existent cheeses).

- **Missing Tests**: One test we haven't implemented yet is simulating multiple players with competing strategies. This would be useful to observe how different player algorithms interact with each other.>



# Documentation

<The project documentation is fairly comprehensive but could be improved in some areas:

- **Missing Documentation**: Some scripts still lack detailed comments, particularly in more complex parts of the code. We plan to add more comments to clarify the logic behind certain functions.
  
- **Clarifications Needed**: Some sections of the code, such as the player algorithms, could benefit from a more detailed explanation of the logic behind each function.>
