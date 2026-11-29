positive = ["happy", "good", "great", "love"]
negative = ["sad", "bad", "angry", "hate"]

history = []
pos = 0
neg = 0
neu = 0

while True:
    msg = input("Enter message (stats/history/reset/exit): ").lower()

    if msg == "exit":
        print("Final Report:", pos, "Positive,", neg, "Negative,", neu, "Neutral")
        break

    elif msg == "stats":
        print(pos, neg, neu)

    elif msg == "history":
        print(history)