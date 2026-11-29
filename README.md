# BlackJack-Counter

A Blackjack counting program developed using Python

## Project Overview

The Blackjack Counter program is a personal project I developed in Python to improve my programming skills and my understanding of the Hi-Lo card-counting system used in Blackjack.

This program was implemented using tuples to hold the available cards and a for loop to iterate through the randomly drawn cards and perform the Hi-Lo calculation. A while loop runs the program repeatedly until the user no longer wants to continue playing.

To simulate the time pressure of real-life Blackjack card counting, I used the time.sleep() function with random.uniform(1, 5) to display the cards for a random duration between 1 and 5 seconds. After the time expires, the program clears the terminal screen and asks the user to enter the running count.

The program then compares the user's count with the actual running count and provides feedback based on whether the answer is correct.

## Program Features 

- The program offers an opportunity to learn and understand the Hi-Lo card-counting system used in Blackjack by counting both the player's and dealer's cards.
- Each card is randomly drawn from a tuple using the `random.choices()` function.
- Cards are displayed for a random duration between 1 and 5 seconds before the terminal screen is cleared.
- Users can guess the running count and receive feedback on whether their answer is correct.
- Users can continue playing multiple rounds without restarting the program.

## Challenges and Solutions

One challenge in implementing this program was simulating real-life Blackjack. I decided to use the `time.sleep()` function and a method to clear the terminal because players have a limited amount of time to count cards during a Blackjack game. I used `random.uniform(1, 5)` to generate a random time delay between 1 and 5 seconds before clearing the terminal screen.

Another challenge is understanding the Hi-Lo system and when to perform calculations. If a card is between 2 and 6, add 1; if it is between 7 and 9, add 0; and if it is between 10 and Ace, subtract 1. I used a for loop to iterate through the drawn cards and tuples to check which group each card belongs to before updating the running count. I do not check cards with a value between 7 and 9 because they do not affect the running count.

## Program Demonstration

<img width="380" height="133" alt="BJ Card Visual + Correct" src="https://github.com/user-attachments/assets/90763610-cbb4-4d3f-a4ee-057f0928ce72" />

This screenshot demonstrates the program providing positive feedback when the user enters the correct running count. It also shows the program randomly generating two cards for the player and two cards for the dealer in the next round.

<img width="247" height="149" alt="BJ Wrong Count" src="https://github.com/user-attachments/assets/516455fc-672b-473e-b6a2-3044a1158678" />

This screenshot demonstrates how the program handles an incorrect running count by displaying "Wrong Count!" and revealing the actual running count. The user can then decide whether to continue playing.

## Video Demonstration

This video demonstrates how my Blackjack Counter program works, including random card generation, the Hi-Lo card-counting system, and user feedback.

[Watch Video Demonstration](https://www.youtube.com/watch?v=BlXaYdg2rsI)

### Hi- Lo Card Counting System

| Card Values     | Count |
|---------------- |-------|
|2, 3, 4, 5, 6    | +1    |
|7, 8, 9          | +0    |
|10, J, Q, K, A   | -1    |
