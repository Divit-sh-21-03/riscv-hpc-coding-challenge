import time
import os

# Set up the grid dimensions
ROWS = 15
COLS = 30

def create_grid(rows, cols):
    """Creates an initial grid with a simple 'Glider' pattern."""
    
    # ITERATION DEMONSTRATION: We iterate over rows and columns to initialize 
    # the 2D array (matrix) with dead cells (0).
    grid = [[0 for _ in range(cols)] for _ in range(rows)]
    
    # Hardcoding a classic "Glider" pattern so the animation actually does something
    grid[1][2] = 1
    grid[2][3] = 1
    grid[3][1] = 1
    grid[3][2] = 1
    grid[3][3] = 1
    
    return grid

def print_grid(grid):
    """Clears the terminal and prints the current state of the grid."""
    
    # Clear command works for Windows ('cls') and Linux/Mac ('clear')
    os.system('cls' if os.name == 'nt' else 'clear')
    
    # ITERATION DEMONSTRATION: We iterate through every single row and cell 
    # to draw the simple ASCII graphics to the terminal.
    for row in grid:
        for cell in row:
            if cell == 1:
                print("█", end="") # Live cell graphic
            else:
                print(".", end="") # Dead cell graphic
        print() # Drop down to the next line at the end of each row

def count_alive_neighbors(grid, r, c):
    """Counts the alive neighbors in the 3x3 block around a specific cell."""
    alive_count = 0
    
    # ITERATION DEMONSTRATION: Iterating through the immediate surrounding cells
    for i in range(-1, 2):
        for j in range(-1, 2):
            if i == 0 and j == 0:
                continue # Skip the core cell itself
            
            # Check boundaries so the code doesn't crash at the edges of the board
            if 0 <= r + i < ROWS and 0 <= c + j < COLS:
                alive_count += grid[r + i][c + j]
                
    return alive_count

def get_next_generation(grid):
    """Calculates the next state of the grid based on Conway's core rules."""
    new_grid = [[0 for _ in range(COLS)] for _ in range(ROWS)]
    
    # ITERATION DEMONSTRATION: This is the core mathematical engine. We must iterate 
    # through the entire matrix to calculate the state change for every cell.
    for r in range(ROWS):
        for c in range(COLS):
            is_alive = grid[r][c]
            neighbors = count_alive_neighbors(grid, r, c)
            
            # Conway's Rules of Life:
            if is_alive == 1 and (neighbors == 2 or neighbors == 3):
                new_grid[r][c] = 1 # Rule 1: Survives
            elif is_alive == 0 and neighbors == 3:
                new_grid[r][c] = 1 # Rule 2: Reproduction
            else:
                new_grid[r][c] = 0 # Rule 3: Dies (Underpopulation/Overpopulation)
                
    return new_grid

def main():
    """Main loop to run the simulation."""
    grid = create_grid(ROWS, COLS)
    max_generations = 50 # Run for 50 frames to show it works, then exit cleanly
    
    # ITERATION DEMONSTRATION: A while-loop acting as the clock/time of the simulation.
    current_generation = 0
    while current_generation < max_generations:
        print_grid(grid)
        grid = get_next_generation(grid)
        time.sleep(0.15) # Pause briefly so the animation is visible to the human eye
        current_generation += 1
        
    print("\nSimulation complete! Glider successfully navigated the matrix.")

if __name__ == "__main__":
    main()