# print("""Twinkle, twinkle, little star,
# How I wonder what you are!
# Up above the world so high,
# Like a diamond in the sky.
# Twinkle, twinkle, little star,
# How I wonder what you are!""")
 

import pyttsx3
engine = pyttsx3.init()
engine.say("I will speak this text")
engine.runAndWait()