import speech_recognition as sr

# create recognizer
r = sr.Recognizer()

# read audio file
with sr.AudioFile("audio.wav") as source:
    print("Reading audio file...")
    audio = r.record(source)

# convert to text
try:
    text = r.recognize_google(audio)
    print("Text:", text)

except sr.UnknownValueError:
    print("❌ Could not understand audio")

except sr.RequestError:
    print("❌ Internet problem")
