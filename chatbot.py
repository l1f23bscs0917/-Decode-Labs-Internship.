from datetime import datetime
import random

print("="*60)
print("🤖 Welcome to RuleBot AI")
print("="*60)
print("Type 'help' to see commands.")
print("Type 'exit' to quit.\n")

while True:

    user = input("You : ").lower().strip()

    if user in ["hi","hello","hey"]:
        print("Bot : Hello! Nice to meet you.")

    elif "good morning" in user:
        print("Bot : Good Morning! Have a wonderful day.")

    elif "good afternoon" in user:
        print("Bot : Good Afternoon!")

    elif "good evening" in user:
        print("Bot : Good Evening!")
    elif "your name" in user:
        print("Bot : My name is RuleBot.")

    elif "who are you" in user:
        print("Bot : I am a Rule-Based AI Chatbot.")

    elif "who made you" in user:
        print("Bot : I was developed in Python using if-else rules.")

    elif "what is ai" in user:
        print("Bot : AI means Artificial Intelligence.")

    elif "machine learning" in user:
        print("Bot : Machine Learning allows computers to learn from data.")

    elif "llm" in user:
        print("Bot : LLM stands for Large Language Model.")
        print("Bot : ChatGPT is an example of an LLM.")

    elif "chatgpt" in user:
        print("Bot : ChatGPT is an AI chatbot based on Large Language Models.")


    elif "python" in user:
        print("Bot : Python is one of the best languages for AI.")

    elif "java" in user:
        print("Bot : Java is also used for software development.")

    elif "c++" in user:
        print("Bot : C++ is fast and powerful.")

    elif user=="time":
        print(datetime.now().strftime("Current Time : %I:%M:%S %p"))

    elif user=="date":
        print(datetime.now().strftime("Today's Date : %d-%m-%Y"))

    elif user=="joke":

        jokes=[
        "Why do programmers love Python? Because it's simple.",
        "Debugging is like being a detective.",
        "AI doesn't sleep, but programmers do."
        ]

        print("Bot :",random.choice(jokes))

    elif user=="calculator":

        try:

            a=float(input("First Number : "))
            op=input("Operator (+,-,*,/) : ")
            b=float(input("Second Number : "))

            if op=="+":
                print("Answer =",a+b)

            elif op=="-":
                print("Answer =",a-b)

            elif op=="*":
                print("Answer =",a*b)

            elif op=="/":

                if b!=0:
                    print("Answer =",a/b)
                else:
                    print("Cannot divide by zero.")

            else:
                print("Invalid Operator")

        except:
            print("Invalid Input")

    elif user=="help":

        print("\n========== COMMANDS ==========")
        print("hi")
        print("hello")
        print("good morning")
        print("good afternoon")
        print("good evening")
        print("what is your name")
        print("who are you")
        print("who made you")
        print("what is ai")
        print("machine learning")
        print("llm")
        print("chatgpt")
        print("python")
        print("java")
        print("c++")
        print("time")
        print("date")
        print("calculator")
        print("joke")
        print("exit")
        print("==============================")

    elif user in ["thanks","thank you"]:
        print("Bot : You're Welcome 😊")

    elif user in ["bye","exit"]:
        print("Bot : Goodbye! Have a nice day.")
        break

    else:
        print("Bot : Sorry, I don't know that.")
        print("Bot : Type 'help' to see available commands.")