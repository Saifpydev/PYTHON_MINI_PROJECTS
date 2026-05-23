#  Rule Based AI Python ChatBot

import datetime
import time

name = input("Swagat h, enter your name :")
presentHour = datetime.datetime.now().hour

if 5 <= presentHour <= 11:
    print("Good morning")
elif 11 <= presentHour <= 17:
    print("Good afternoom,", name)
elif 17 <= presentHour <= 20:
    print("Good evening,", name)
else:
    print("Good nigt,", name)    


print("Namaste! Welcome to Your ChatBot")
print("You can ask me basic question, Type 'bye' to exit from the bot")

# ChatBot Memory Creation [ dictionary of responses]

responses = {
    "hello": "Hi, Welcome. How can I help you?",
    "how are you": "I am very fine. Thank you",
    "who are you": "I am smart AI chatbot",
    "motivate me": "Keep going. Every bug of your project makes you a better developer Best",
    "happy": "Great to hear that",
    "function kya hote hai": "Jakar chapter 7 padho"

}

# Method/function to get response of ChatBot

def getResponseOfBot(userQuestion):
    userQuestion = userQuestion.lower()
    for eachKey in responses:
        if eachKey ==  userQuestion:
            return responses[eachKey]
    return "I am not able to tell that yet, I am still in learning mode mai jald hi ye shik lu ga" 
   
    
# Take user Input

while True:
    userInput = input("Please ask your question:")
    reply = getResponseOfBot(userInput)
    print("Bot Response :", reply)

    if "bye" in userInput.lower():
         break
