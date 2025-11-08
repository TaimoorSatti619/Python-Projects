import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary
import requests

#pip install speechrecognition pyaudio
#pip install setuptools

# recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()



def processCommand(c):
  if "open google" in c.lower():
    webbrowser.open("https://www.google.com")
  elif "open youtube" in c.lower():
    webbrowser.open("https://www.youtube.com")
  elif "open gmail" in c.lower():
    webbrowser.open("https://www.gmail.com")
  elif "open linkedin" in c.lower():
    webbrowser.open("https://www.linkedin.com")
  elif "open facebook" in c.lower():
    webbrowser.open("https://www.facebook.com")

  # For Musics 
  elif c.lower().startswith("play"):
    song = c.lower().split(" ")[1]
    link = musicLibrary.music[song]
    webbrowser.open(link)

  # For News
  # elif "news" in c.lower():
    
  















# ------------------------------------------------------------#
if __name__ == "__main__":
    speak("Initializing Jarvis....")
    while True:
      # Listen for the Wake Word  "Jarvis"
      # obtain audio from the microphone

      r = sr.Recognizer()

      print("Recognizing....")
      try:
        with sr.Microphone() as source:
          print("Listening....")
          audio = r.listen(source, timeout=5, phrase_time_limit=3)

        word = r.recognize_google(audio)
        print(word)
        if(word.lower() == "jarvis"):
            speak("yesss")

            print("yesss")

            # Listen for the Command
            with sr.Microphone() as source:
              print("Jarvis is Active....")
              audio = r.listen(source)
              command = r.recognize_google(audio)

              processCommand(command)

      except Exception as e:
        print("Error; {0}".format(e))