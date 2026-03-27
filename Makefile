# Makefile

# Variables
PYTHON = python
PIP = pip
SRC_DIR = src
TEST_DIR = test
OUTPUT_DIR = output
REQUIREMENTS = requirements.txt
# Phony targets
.PHONY: run test clean install help
# Targets

# Install dependencies
install:
	@echo "Installing dependencies..."
	$(PIP) install -r $(REQUIREMENTS)

# Run the main program
run:
	@echo "Running the main program..."
	$(PYTHON) $(SRC_DIR)/main.py

# Run tests
test:
	@echo "Running unit tests..."
	$(PYTHON) -m unittest discover -s $(TEST_DIR) -p "*.py"

# Clean generated files
clean:
	@echo "Cleaning up generated files..."
	rm -rf $(OUTPUT_DIR)/*.parquet
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete

# Help message
help:
	@echo "Makefile Usage:"
	@echo "  make install   - Install required dependencies"
	@echo "  make run       - Run the main python script"
	@echo "  make test      - Run unit tests in the 'test/' directory"
	@echo "  make clean     - Remove generated output files and caches"
	@echo "  make help      		- Display this help message"
	
