
# Project Report

## Executive Summary:

The goal is to build a thermostat that optimizes energy consumption, assuming the user's desired temperature is 22 degrees Celsius. The room temperature can be between 16 and 25 degrees, in half-degree increments. The thermostat must decide, in half-hour intervals, whether to turn the heating on or off.

With the heating on, after half an hour, the room temperature will have risen by half a degree, a degree, remained the same, or dropped by half a degree with different probabilities.

With the heating off, the temperature in half an hour will have dropped by half a degree, risen by half a degree, or will not have changed with different probabilities.

Exceptions: if the temperature is 16° it cannot go any lower. If it is 25, it cannot go any higher, and if it is 24.5, it can only go up by half a degree.

The thermostat will be based on the optimal policy of the corresponding MDP for this problem, with the objective that the real temperature coincides with 22 degrees, at which point the thermostat stops working.

## Objectives:

The main objective of the practice is to find the optimal policy to reach the target state (22 degrees). We have to identify the necessary tasks to reach this objective using Python.

Since the statement does not mention the costs of the actions, we must perform an analysis of the costs that could be used.

## Formal description of the MDP model:

The first step is to identify the set of states, the set of actions, the conditional probability tables and the costs of the actions.

The set of states is S = {16, 16.5, 17, 17.5, 18, 18.5, 19, 19.5, 20, 20.5, 21, 21.5, 22, 22.5, 23, 23.5, 24, 24.5, 25}. The goal state is 22.

There are two possible actions: turn the heating on or off.

The table of conditional probabilities for the “turn on” action is as follows:
(Table not included in this markdown file, please refer to the excel file `turn_on_probabilities.xlsx`)

The table of conditional probabilities for the “turn off” action is as follows:
(Table not included in this markdown file, please refer to the excel file `turn_off_probabilities.xlsx`)

The cost of executing each action is not defined and will be discussed in the next section.

## Detailed analysis of the cost model:

The cost model for this problem will depend on the energy consumption of the heating and the time it is on. In each half-hour interval, if the thermostat decides to turn on the heating, it will incur a turn-on cost. If it decides to turn off the heating, it incurs a turn-off cost.

These mainly depend on the type of heating system used and the cost of electricity. For example, gas or diesel heaters have relatively low connection and disconnection costs, while electric heaters may have higher costs. In addition, the cost of turning on and off also depends on the frequency with which the thermostat turns the heating system on and off.

It is also important to take into account the energy consumption of the heating system and its efficiency, since a less efficient system will need more energy to maintain the desired temperature, and therefore will have a higher turn-on cost.

## Project Phases:

To carry out this project, we first learned how both the MDP and the Bellman equation/value iteration algorithm work in order to give us an idea of ​​how to create the program to represent the problem. As there were a large number of iterations, we had to implement the code using Python. For the conditional probability tables we have used Excel and imported them into Python using the read_excel() method of the Pandas library.

The value iteration algorithm for each state s with the Bellman equation is as follows:

Vk[s] = min a∈A(s){c(a) + ∑s'∈S P(s'|s, a)Vk-1[s']}, where A(s) are the possible actions.

In our case, using the values ​​of the conditional probability tables, the equation becomes:

Vk[s] = min{c(on) + 0.1Vk-1[s-0.5] + 0.2Vk-1[s] + 0.5Vk-1[s+0.5] + 0.2Vk-1[s+1],
c(off) + 0.7Vk-1[s-0.5] + 0.2Vk-1[s] + 0.1Vk-1[s+0.5]}

for any temperature other than 16, 24.5 and 25 degrees. For these temperatures, the equations are slightly different, so we create exceptions using if_else in Python.

Next, using the values ​​obtained from this algorithm, we calculate the optimal policy for each state with the following formula:

π[s] = argmina[c(a) + ∑s'∈S P(s'|s,a)V[s']].

Finally, we transform the vector of optimal policies into a dictionary so that the results are more readable.

Throughout the code we use constants to make it as generic as possible, so that the values ​​can be modified very easily if the input data changes.

## Budget:

Considering that the average salary of a junior programmer is 26301 euros per year or 13.49 euros per hour, and considering that this work took approximately 15 hours for the two people, including both the implementation of the code and the writing of the report, the cost would be of
15h * €13.49/h = €202.35 for two people, so €101.18 for each person on the team.

## Conclusions:

This project was very useful because we were able to apply what we learned during the course to a real problem that could arise in the future. With what we have been able to gain more experience, which is certainly the most useful tool to tackle new projects.

In this specific project, we realized how important it is to find a balance between the cost (and therefore, the efficiency) of the heating and the comfort of the user. As has been seen in the cost analysis section, so that the heating is as efficient as possible and, at the same time, satisfies the user, the difference between the cost of turning it on and turning it off should not be too high.
