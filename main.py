import datetime
import random
print("Hello, I am your WhatsApp Assistant")
name = input("What is your name? ")
print("Nice to meet you,", name)
jokes = ["Why did the phone go to school? To get smarter!", "Why did the computer go to the doctor? It had a virus!", "What do you call a fish without eyes? A fsh!", "Why did the math book look sad? It had too many problems!"]
while True:
  print("1 = Joke, 2 = Time, 3 = Exit, 4 = Calculator, 5 = Random Joke")
  choice = input("Choose 1/2/3/4/5: ")
  if choice == "1":
    print("Why did the phone go to school? To get smarter!")
  elif choice == "2":
    print(datetime.datetime.now())
  elif choice == "3":
    print("Bye,", name)
    break
  elif choice == "4":
    a = int(input("First number: "))
    b = int(input("Second number: "))
    print("Answer:", a + b)
  elif choice == "5":
    print(random.choice(jokes))
  else:
    print("Invalid choice, try again")
