import datetime
print("Hello, I am your WhatsApp Assistant")
name = input("What is your name? ")
print("Nice to meet you,", name)
while True:
  print("1 = Joke, 2 = Time, 3 = Exit")
  choice = input("Choose 1/2/3: ")
  if choice == "1":
    print("Why did the phone go to school? To get smarter!")
  elif choice == "2":
    print(datetime.datetime.now())
  elif choice == "3":
    print("Bye,", name)
    break
