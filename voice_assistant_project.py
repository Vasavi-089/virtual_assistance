
import speech_recognition as sr
import pyttsx3
import webbrowser
import os
import requests

engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def take_command():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        audio = recognizer.listen(source)
        try:
            command = recognizer.recognize_google(audio)
            print("You said:", command)
            return command.lower()
        except sr.UnknownValueError:
            speak("Sorry, I did not understand.")
            return ""

def get_weather():
    city = "Hyderabad"
    api_key = "a7b293a4e89947d6c6acf0e8d3b7e859"  # Replace with your OpenWeatherMap API key
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    response = requests.get(url).json()
    if response.get("main"):
        temp = response["main"]["temp"]
        desc = response["weather"][0]["description"]
        speak(f"The temperature in {city} is {temp}°C with {desc}.")
    else:
        speak("Unable to fetch weather data.")

def process_command(command):
    if "open gmail" in command:
        speak("Opening Gmail")
        webbrowser.open("https://mail.google.com")
    elif "weather" in command:
        speak("Fetching weather")
        get_weather()
    elif "read email" in command:
        speak("This feature is under development.")
    elif "search" in command:
        search_query = command.replace("search", "")
        speak(f"Searching {search_query}")
        webbrowser.open(f"https://www.google.com/search?q={search_query.strip()}")
    elif "play music" in command:
        speak("Playing music")
        music_path = "C:\\Users\\YourName\\Music\\song.mp3"  # Replace with your actual music file path
        os.startfile(music_path)
    else:
        speak("Sorry, I didn't understand the command.")

if __name__ == "__main__":
    speak("Hello, I am your virtual assistant.")
    while True:
        command = take_command()
        if command:
            if "exit" in command or "stop" in command:
                speak("Goodbye!")
                break
            process_command(command)
