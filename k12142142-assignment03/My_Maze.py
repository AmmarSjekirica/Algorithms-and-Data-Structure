from typing import List, Tuple

# Using constants might make this more readable.
START = 'S'
EXIT = 'X'
VISITED = '.'
OBSTACLE = '#'
PATH = ' '

class Maze:
    """Maze object, used for demonstrating recursive algorithms."""
    RIGHT = (0,  1)
    DOWN  = (1,  0)
    LEFT  = (0, -1)
    UP    = (-1,  0)
    DIRS  = [DOWN, RIGHT, UP, LEFT]

    def __init__(self, maze_str: str):
        """Initialize Maze.

        Args:
            maze_str (str): Maze represented by a string,
            where rows are separated by newlines (\n).

        Raises:
            ValueError, if maze_str is invalid, i.e. if it is not the correct type,
            if any of its dimensions is less than three, or if it contains
            characters besides {'\n', ' ', '*'}.
        """
        if len(maze_str) == 0:
            raise ValueError("Empty maze!")
        if not (isinstance(maze_str, str)) :
            raise ValueError("maze_str is not the correct type!")
        for i in maze_str:
            if i not in (OBSTACLE, PATH, "\n"):
                raise ValueError("maze_str contains invalid characters!")

        # We internally treat this as a List[List[str]], as it makes indexing easier.

        self._maze = list(list(row) for row in maze_str.splitlines())

        R, C = len(self._maze), len(self._maze[0])
        #        print(f"{R} X {C}, range(R): {range(R)}, range(C): {range(C)}")
        if R < 3 or C < 3:
            raise ValueError("Maze's dimensions is less than three!")

        self._exits: List[Tuple[int, int]] = []

        self._max_recursion_depth = 0
        # TODO: Adjust to raise ValueError

    def __str__(self) -> str:
        return '\n'.join(''.join(row) for row in self._maze)
        __repr__ = __str__

    def find_exits(self, start_row: int, start_col: int, depth: int = 0 ) -> bool:
        """Find and save all exits into `self._exits` using recursion, save
        the maximum recursion depth into 'self._max_recursion_depth' and mark the maze.

        An exit is an accessible from S empty cell on the outer rims of the maze.

        Args:
            start_row (int): row to start from. 0 represents the topmost cell.
            start_col (int): column to start from; 0 represents the leftmost cell.
            depth (int): Depth of current iteration.

        Raises:
            ValueError: If the starting position is out of range or not walkable path.
        """
#        pass
        # TODO

        # if self.maze[start_row][start_col] == EXIT:
        #   # base case - endpoint has been found
        #     return True
        # else:
        #     return False

        if depth == 0:
            if start_row < 0 or start_col < 0 or start_row >= len(self._maze) or start_col >= len(self._maze[0]) :
                raise ValueError("Starting position is outside of maze!")
            else:
                self._maze[start_row][start_col] = START

        depth += 1

        # mark the exits
        if self._maze[start_row][start_col] == PATH:
            self._maze[start_row][start_col] = VISITED
            if start_col in (0, len(self._maze[0])-1):
                self._maze[start_row][start_col] = EXIT
            if start_row in (0, len(self._maze) - 1):
                self._maze[start_row][start_col] = EXIT

        # check if exit found, append to the list of exits
        if self._maze[start_row][start_col] == EXIT:

            if depth > self._max_recursion_depth:
               self._max_recursion_depth = depth

            self._exits.append((start_row, start_col))
            return True

        # iterate through the directions  LEFT, UP, RIGHT, DOWN
        for dir in Maze.DIRS:
            dx, dy = dir[0], dir[1]
            nx, ny = start_row + dx, start_col + dy

            if nx >= 0 and ny >= 0 and nx < len(self._maze) and ny <  len(self._maze[0]) and \
               self._maze[nx][ny] in (PATH, EXIT): # and self._maze[nx][ny] != VISITED :
                  self.find_exits(nx, ny, depth)
                  #  return True  # solution found!

        if len(self.exits) == 0:
            return False

    @property
    def exits(self) -> List[Tuple[int, int]]:
        """List of tuples of (row, col)-coordinates of currently found exits."""
        return self._exits

    @property
    def max_recursion_depth(self) -> int:
        """Return the maximum recursion depth after executing find_exits()."""
        return self._max_recursion_depth

# to run single test
if __name__ == "__main__":
    mazestr = "######\n"
    mazestr += "#    #\n"
    mazestr += "## # #\n"
    mazestr += "#  #  \n"
    mazestr += "# ## #\n"
    mazestr += "#### #\n"
    maze = Maze(mazestr)
    print("Maze loaded:")
    print(maze)

    print(maze.find_exits(1, 1, 0))
    print(maze)
    print(maze.exits)
    print(maze.max_recursion_depth)
