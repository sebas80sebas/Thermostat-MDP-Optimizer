import numpy as np
import pandas as pd

# Initialize all input data:

temp_min = 16
temp_max = 25

# Check that the maximum temperature is greater than the minimum temperature, otherwise stop the program
if temp_min > temp_max:
    print('Error: la temperatura mínima es más alta que la temperatura máxima')
    quit()

# Define all states and the goal state
states = [temp_min + i/2 for i in range(2*(temp_max - temp_min) + 1)]
print('Todos los posible estados son: ',states,'\n')

goal_state = 22
# Check that the goal state is among the states, otherwise stop the program
if goal_state in states:
    print('El estado meta es: ', goal_state,'\n')
else: 
    print('Error: el estado meta no es entre de los estados')
    quit()

print('Hay dos posible acciones, encendir o apagar \n')

# Read and print the Excel files with the conditional probability tables
prob_on = pd.read_excel(r"C:\Users\marta\Desktop\AI\Probabilidad_encendido.xlsx", index_col=0)
prob_off = pd.read_excel(r"C:\Users\marta\Desktop\AI\Probabilidad_apagado.xlsx", index_col=0)

print('La tabla de probabilidades condicionadas para la accion encendir es: \n')
print(prob_on,'\n')
print('La tabla de probabilidades condicionadas para la accion apagar es: \n')
print(prob_off,'\n')

# Action costs
cost_on = 100
cost_off = 100

# Check that the cost of turning off is less than or equal to the cost of turning on, otherwise stop the program
if cost_off <= cost_on:
    print('El coste de encendir es: ', cost_on)
    print('El coste de apagar es: ', cost_off,'\n')
else:
    print('Error: el costo de apagado es mayor que el costo de encendido')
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

print('El vector de los valores finales es:')
print(V,'\n')
print('El número de iteraciones para alcanzar la tolerancia deseada es: ',k,'\n')

# Define the optimal policy:

# Initialize the vector
optimal_policy = [''] * len(states)

# Iterate through each state and add each element to the optimal policy vector
for s in range(len(states)):
    if s == (goal_state - temp_min)*2: 
        optimal_policy[s] = 0  # optimal policy is not defined for the goal state because it is an absorbing state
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

    # print('el coste de encendido para el estado ',s,' es: ', turning_on)
    # print('el coste de apagado para el estado ',s,' es: ', turning_off,'\n')

    # For each state, choose the action with the lowest cost (except for the goal state)
    if s != (goal_state - temp_min)*2:
        if turning_on < turning_off:
            optimal_policy[s] = 'encendido'
        else:
            optimal_policy[s] = 'apagado'


# Transform the optimal policy vector into a dictionary to better understand the results and print it
policy_dict = dict(zip(states, optimal_policy))
print('La política óptima es: ')
print(policy_dict)
