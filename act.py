import colorama
from colorama import Fore, Style
from textblob import TextBlob
colorama.init()
print(f"{Fore.YELLOW}Welcome to the TextBlob Sentiment Analysis Tool!{Style.RESET_ALL}")
user_name = input(f"{Fore.CYAN}Please enter your name: {Style.RESET_ALL}")
if not user_name:
    user_name = "Mystery Agent"
conversation_history = []
print(f"\n{Fore.CYAN}Hello, {user_name}! Let's start the conversation.{Style.RESET_ALL}")
print(f"Type a sentence, and I'll analyze your sentiment with TextBlob.{Style.RESET_ALL}")
print(f"Type '{Fore.RED}exit{Fore.CYAN} to quit {Fore.GREEN} reset {Fore.BLUE} History'")
while True:
    user_input = input(f"{Fore.CYAN}{user_name}: {Style.RESET_ALL}")
    if user_input.lower() == "exit":
        print(f"{Fore.YELLOW}Goodbye, {user_name}!{Style.RESET_ALL}")
        break
    elif user_input.lower() == "reset":
        conversation_history = []
        print(f"{Fore.YELLOW}Conversation history has been reset.{Style.RESET_ALL}")
        continue
    elif user_input.lower() == "history":
        print(f"{Fore.YELLOW}Conversation History:{Style.RESET_ALL}")
        for entry in conversation_history:
            print(entry)
        continue
    else:
      print(f"{Fore.CYAN}TextBlob: {Style.RESET_ALL}")
      blob = TextBlob(user_input)
      sentiment = blob.sentiment
      polarity = sentiment.polarity
      if sentiment > 0:
        print(f"{Fore.GREEN}Positive{Style.RESET_ALL}")
      elif sentiment < 0:
        print(f"{Fore.RED}Negative{Style.RESET_ALL}")
      else:
        print(f"{Fore.YELLOW}Neutral{Style.RESET_ALL}")
        
        