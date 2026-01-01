import numpy as np
import pandas as pd

# Initialize all input data:

temp_min = 16
temp_max = 25

# Check that the maximum temperature is greater than the minimum temperature, otherwise stop the program
if temp_min > temp_max:
    print('Error: The minimum temperature is higher than the maximum temperature.')
    quit()

# Define all states and the goal state
states = [temp_min + i/2 for i in range(2*(temp_max - temp_min) + 1)]
print('All possible states are: ',states,'\n')

goal_state = 22
# Check that the goal state is among the states, otherwise stop the program
if goal_state in states:
    print('The goal state is: ', goal_state,'\n')
else: 
    print('Error: The goal state is not within the possible states.')
    quit()

print('There are two possible actions: turn on or turn off \n')

# Read and print the Excel files with the conditional probability tables
prob_on = pd.read_excel(r"turn_on_probabilities.xlsx", index_col=0)
prob_off = pd.read_excel(r"turn_off_probabilities.xlsx", index_col=0)

print('The conditional probability table for the "turn on" action is: \n')
print(prob_on,'\n')
print('The conditional probability table for the "turn off" action is: \n')
print(prob_off,'\n')

# Action costs
cost_on = 100
cost_off = 100

# Check that the cost of turning off is less than or equal to the cost of turning on, otherwise stop the program
if cost_off <= cost_on:
    print('The cost of turning on is: ', cost_on)
    print('The cost of turning off is: ', cost_off,'\n')
else:
    print('Error: The cost of turning off is greater than the cost of turning on.')
    quit()


# Value iteration for each state with the Bellman equation:

# Initialize the V vector (called V_old)
V_old = np.zeros(len(states))

# Define V as the first iteration
V = np.ones(len(states)) * min(cost_on, cost_off)
V[(goal_state - temp_min)*2] = 0  # V at the goal state (in this case 22 degrees) is always zero

# Define the tolerance:
tol = 10 ** -5 

# Iterate until max_s|V(s)_t − V(s)_t+1| ≤ tol
k = 1  # Already performed the first iteration
while np.max(V - V_old) > tol:
    V_old = np.copy(V)
    for s in range(len(states)):
        if s == 0:  # At the first position there is the minimum temperature (in this case 16 degrees), so it cannot decrease more
            V[s] = min(cost_on + prob_on.iloc[s,s]*V_old[s] + prob_on.iloc[s,s+1]*V_old[s+1] + prob_on.iloc[s,s+2]*V_old[s+2], 
                       cost_off + prob_off.iloc[s,s]*V_old[s] + prob_off.iloc[s,s+1]*V_old[s+1])
        elif s == (goal_state - temp_min)*2:
            V[s] = 0  # goal state
        elif s == (temp_max - temp_min)*2 - 1:  # At the penultimate position (in this case 24.5 degrees) it cannot increase by one degree
            V[s] = min(cost_on + prob_on.iloc[s,s-1]*V_old[s-1] + prob_on.iloc[s,s]*V_old[s] + prob_on.iloc[s,s+1]*V_old[s+1], 
                       cost_off + prob_off.iloc[s,s-1]*V_old[s-1] + prob_off.iloc[s,s]*V_old[s] + prob_off.iloc[s,s+1]*V_old[s+1])
        elif s == (temp_max - temp_min)*2:  # At the last position there is the maximum temperature (in this case 25 degrees), so it cannot increase more
            V[s] = min(cost_on + prob_on.iloc[s,s-1]*V_old[s-1] + prob_on.iloc[s,s]*V_old[s], 
                       cost_off + prob_off.iloc[s,s-1]*V_old[s-1] + prob_off.iloc[s,s]*V_old[s])
        else:
            V[s] = min(cost_on + prob_on.iloc[s,s-1]*V_old[s-1] + prob_on.iloc[s,s]*V_old[s] + prob_on.iloc[s,s+1]*V_old[s+1] + prob_on.iloc[s,s+2]*V_old[s+2], 
                       cost_off + prob_off.iloc[s,s-1]*V_old[s-1] + prob_off.iloc[s,s]*V_old[s] + prob_off.iloc[s,s+1]*V_old[s+1])
    k = k+1

print('The final value vector is:')
print(V,'\n')
print('The number of iterations to reach the desired tolerance is: ',k,'\n')

# Define the optimal policy:

# Initialize the vector
optimal_policy = [''] * len(states)

# Iterate through each state and add each element to the optimal policy vector
for s in range(len(states)):
    if s == (goal_state - temp_min)*2: 
        optimal_policy[s] = 'goal'  # optimal policy is not defined for the goal state because it is an absorbing state
    elif s == 0:  # first position
        turning_on = cost_on + prob_on.iloc[s,s]*V[s] + prob_on.iloc[s,s+1]*V[s+1] + prob_on.iloc[s,s+2]*V[s+2]
        turning_off = cost_off + prob_off.iloc[s,s]*V[s] + prob_off.iloc[s,s+1]*V[s+1]
    elif s == (temp_max - temp_min)*2 - 1:  # penultimate position
        turning_on = cost_on + prob_on.iloc[s,s-1]*V[s-1] + prob_on.iloc[s,s]*V[s] + prob_on.iloc[s,s+1]*V[s+1]
        turning_off = cost_off + prob_off.iloc[s,s-1]*V[s-1] + prob_off.iloc[s,s]*V[s] + prob_off.iloc[s,s+1]*V[s+1]
    elif s == (temp_max - temp_min)*2:  # last position
         turning_on = cost_on + prob_on.iloc[s,s-1]*V[s-1] + prob_on.iloc[s,s]*V[s]
         turning_off = cost_off + prob_off.iloc[s,s-1]*V[s-1] + prob_off.iloc[s,s]*V[s]
    else:
        turning_on = cost_on + prob_on.iloc[s,s-1]*V[s-1] + prob_on.iloc[s,s]*V[s] + prob_on.iloc[s,s+1]*V[s+1] + prob_on.iloc[s,s+2]*V[s+2]
        turning_off = cost_off + prob_off.iloc[s,s-1]*V[s-1] + prob_off.iloc[s,s]*V[s] + prob_off.iloc[s,s+1]*V[s+1]

    # For each state, choose the action with the lowest cost (except for the goal state)
    if s != (goal_state - temp_min)*2:
        if turning_on < turning_off:
            optimal_policy[s] = 'turn_on'
        else:
            optimal_policy[s] = 'turn_off'


# Transform the optimal policy vector into a dictionary to better understand the results and print it
policy_dict = dict(zip(states, optimal_policy))
print('The optimal policy is: ')
print(policy_dict)
