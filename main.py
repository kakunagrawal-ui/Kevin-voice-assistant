import speech_recognition as sr
import webbrowser
import pyttsx3
import musiclibrary
import random
import requests
from client import client
from dotenv import load_dotenv
import os

load_dotenv()


#from gtts import gTTS
# from openai import OpenAI
recognizer = sr.Recognizer()
recognizer.operation_timeout = 10
engine = pyttsx3.init()
newsapi = os.getenv("news api key")

def speak(text):
    print("kevin:", text)
    engine=pyttsx3.init(driverName='sapi5')
    engine.say(text)
    engine.runAndWait()


# def speak(texts):
#     print("Kevin:", texts)
#     tts = gTTS(texts)
#     tts.save("temp.mp3")
chat_history=[{"role": "system", "content": "You are Kevin, a friendly and intelligentai voice  assistant. give clear "
"and concise answers. You can understand context"}]
def ai_process(command):
    try:
        response = client.interactions.create(
            model="gemini-3.5-flash-lite",
            input=command,
            timeout=60,
            system_instruction="You are Kevin. Give descriptive, clear answers."
        )
        return response.output_text or "No response received."

    except Exception as e:
        print("Gemini error:",type(e).__name__,str(e))
        return "AI request failed."


if __name__ == "__main__":
    speak("Initializing Kevin")

    try:
        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            print("Ready.")

            while True:
                print("Listening...")

                try:
                    audio = recognizer.listen(source,timeout=5,phrase_time_limit=5)

                    command = recognizer.recognize_google(audio).lower().strip()
                    print(f"You said: {command}")

                    # Check exit commands first
                    if "exit" in command or "quit" in command or "stop listening" in command:
                        speak("Exiting Kevin. Goodbye!")
                        break

                    elif "kevin" in command:
                        speak("Yes, how can I assist you?")

                    elif "open youtube" in command:
                        speak("Opening YouTube")
                        webbrowser.open("https://www.youtube.com")

                    elif "open google" in command:
                        speak("Opening Google")
                        webbrowser.open("https://www.google.com")

                    elif "open instagram" in command:
                        speak("Opening Instagram")
                        webbrowser.open("https://www.instagram.com")

                    elif "play music" in command:
                        songs = list(musiclibrary.music.values())

                        if songs:
                            speak("Playing music")
                            link = random.choice(songs)
                            webbrowser.open(link)
                        else:
                            speak("Your music library is empty.")
                    
                    elif "news" in command:
                        speak("Fetching news")
                        r = requests.get("https://newsapi.org/v2/everything",params={"q": "India", "language": "en", "pageSize": 5, "apiKey": newsapi},timeout=10)
                        articles = r.json().get("articles", [])
                        for a in articles:
                            speak(a["title"])
                        if not articles:
                            speak("Sorry, no news found.")
                

                    else:
                        result = ai_process(command)
                        speak(result)

                except sr.WaitTimeoutError:
                    print("No speech detected. Listening again.")

                except sr.UnknownValueError:
                    speak("Sorry, I could not understand the audio.")

                except sr.RequestError as error:
                    speak("The speech recognition service is unavailable.")
                    print(f"Recognition error: {type(error).__name__}: {error}")

    except OSError as error:
        print(f"Microphone error: {type(error).__name__}: {error}")
        speak("I could not access the microphone. Check that it is connected and enabled.")
