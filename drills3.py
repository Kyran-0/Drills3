# # Set 1


# #Excercise 1.1
list = ["Mercury", "Venus", "Earth", "Mars"]
print(list)
print("The first planet is", list[0])
print("We live on", list[2], "!")

# #Excercise 1.2

list = ["Mercury", "Venus", "Earth", "Mars"]
list[1] = "Vesta"
list.append("Jupiter")
list.remove("Mercury")
print(list)

# # Set 2


# # Excerise 2.1

movie = ["Jaws", "Alien", "E.T.", "Dune"]
for item in movie:
    print("I like to watch movies like", item)

# Excercise 2.2 
print("T - 7 seconds until lift off!")
for countdown in range(7,0,-1):
    print(countdown)
print("Lift off!")

# # Set 3


# # Excercise 3.1

ticketsLeft = 10


while ticketsLeft > 0:
    if ticketsLeft == 1:
        print(ticketsLeft, "ticket left")
        
    elif ticketsLeft == 0:
        print("Sorry! We sold out their are 0 tickets left")
    else:
        print(ticketsLeft, "tickets left")
        
    ticketsLeft -= 1

# # Excercise 3.2

secretWord = "Python"
guess = input("Guess the secret word: ")
# while guess != secretWord:
#     print("Incorrect! Try Again.")
#     guess = False
# if guess == False:
#     guess = input("Guess the secret word: ")
# elif guess == secretWord:
#    guess = True
# if guess == True:
#     print("You guessed the secret word!")

# # Unnecessarily complex

while guess != secretWord:
    guess=input("Incorrect! Try Again > ")
    
print("you guessed it")