# Thermostat-MDP-Optimizer

A Python project that implements a thermostat optimization algorithm using a Markov Decision Process (MDP). It finds the optimal policy to control a heater based on state transition probabilities and costs.

## Project Overview

This project implements a thermostat optimization algorithm using a Markov Decision Process (MDP). The goal is to determine the optimal policy for turning a heater on or off to reach a target temperature of 22 degrees Celsius while minimizing energy consumption.

The core logic is contained in the `thermostat_optimizer.py` script. This script uses the value iteration algorithm to solve the MDP. The conditional probability tables for the thermostat's state transitions are stored in two Excel files: `turn_on_probabilities.xlsx` and `turn_off_probabilities.xlsx`.

The project is documented in the `Thermostat_Optimization_Report.md` file, which provides a detailed explanation of the MDP model, the value iteration algorithm, and the results.

## Technologies
*   Python
*   pandas
*   numpy

## Getting Started

### Prerequisites
*   Python 3
*   pip

### Installation
1.  Clone the repository:
    ```bash
    git clone https://github.com/your-username/Thermostat-MDP-Optimizer.git
    ```
2.  Install the required Python libraries:
    ```bash
    pip install pandas numpy openpyxl
    ```

### Running the script
To run the optimization script, execute the following command in your terminal:
```bash
python3 thermostat_optimizer.py
```
The script will print the final value vector and the optimal policy for each temperature state.

## Development Conventions

*   **Configuration:** The transition probabilities for the MDP are defined in the `.xlsx` files. To modify the model's behavior, you can edit these files.
*   **Parameters:** Key parameters such as minimum/maximum temperature, goal state, and action costs are hardcoded at the beginning of the `thermostat_optimizer.py` script.
