words = ["sun", "moon", "earth", "mars", "venus", "jupiter", "venus", "moon", "sun"]

upper_words={w.capitalize() for w in words if len(w)>4}
print(upper_words)