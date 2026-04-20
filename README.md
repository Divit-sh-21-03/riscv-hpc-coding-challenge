# LFX Mentorship Coding Challenge: Conway's Game of Life

This repository contains my submission for the "Broadening the RISC-V High Precision Code Base and Reach" mentorship coding challenge.

I chose to implement Conway's Game of Life in Python. I selected this specific algorithm because computing the grid state relies entirely on iterating through 2D arrays (matrices). This serves as a lightweight demonstration of the foundational array manipulation required for the dense linear algebra and HPC algorithms central to this mentorship.

## Challenge Requirements Addressed

* **Iteration:** The script relies on nested `for` and `while` loops to calculate neighbor states, update the grid matrix, and drive the simulation clock. These specific blocks are explicitly identified with comments in the source code.
* **Simple Graphics:** To align with standard Linux server environments, the script avoids bloated GUI libraries. It utilizes standard ASCII character mapping and terminal clearing to render the simulation directly in the command line.

## How to Run

The simulation is configured with a simple "Glider" seed and will run for 50 generations before exiting cleanly. You can execute the code using the included Makefile or standard Python commands.

**Using Make (Recommended):**
```bash
make run