# Makefile for Game of Life

.PHONY: run clean

run:
	@echo "Starting Conway's Game of Life..."
	python3 game_of_life.py

clean:
	@echo "No build artifacts to clean for Python script."