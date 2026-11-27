from gtts import gTTS
import os


voice=gTTS(text="Hello developers Welcome to OneTeam . Wish you guys a happy learning journey",lang="en")

voice.save("greet.mp3")
os.system("start greet.mp3")