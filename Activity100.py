import re, random
from colorama import Fore, init
init(autoreset=True)
destinations = {
    "beaches":["Bali", "Maldives", "Phuket"], 
    "mountains":["Swiss alps","Rockys","Himalayas"],
    "cities":["Tokyo","Paris","New york"]}
jokes = ["why don't proggrammers like nature? Too many bugs!",
"why did the computer go to the doctor? Because it had a virus!",
"Why do travelers always feel warm? beause of there hot spots"]
def normalize_input(text):
    return re.sub(r"\s+","",text.strip().lower())
def recomend():
    print(Fore.CYAN+"Travelbot: Beaches, Mountains or cities")
    preference = input(Fore.YELLOW+"You:")
    preference = normalize_input(preference)
    if preference in destinations:
        suggestion = random.choice(destinations[preference])
        print(Fore.GREEN + f"Travelbot: how about {suggestion}?")
        print(Fore.CYAN+"Travelbot: do you like it (yes/no)")
        answer = input(Fore.YELLOW+"you:").lower()
        if answer == "yes":
            print(Fore.GREEN+f"Travelbot: Awesome!Enjoy{suggestion}!")
        elif answer == "no":
            print(Fore.RED+f"Travelbot: Lets find another!")
            recomend()
        else:
            print(Fore.RED+"Travelbot: sorry I dont")