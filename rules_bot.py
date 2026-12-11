print("Hello! I am college helper. Type bye to stop.")
while True:
    question=input("library: ").lower()
    if question=="bye":
        print("Bot: GoodBye!")
        break
    elif "library" in question:
        print("Bot: The Library is open 8.30 am to 6.00 pm,Monday To Saturday.")
    elif "bus" in question:
        print("Bot: Apply for a bus pass at the transport office.")
    else:
        print("Bot: I do not know. Please contact office.")

        
    