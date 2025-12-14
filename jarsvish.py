import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLib
import requests

recognizer=sr.Recognizer()
engine=pyttsx3.init()
newsapi="5a85c585164e450590f389459b6cd943"

def speak(text):
    engine.say(text)
    engine.runAndWait()
    
def processCommand(c):
    if "open youtube" in c.lower():
        webbrowser.open("http://youtube.com")
    elif "open linkedin" in c.lower():
        webbrowser.open("http://linkedin.com")   
    elif "open facebook" in c.lower():
        webbrowser.open("http://facebook.com")
    elif "open google" in c.lower():
        webbrowser.open("http://google.com") 
    elif c.lower().startswith("play"):
        song=c.lower().split(" ")[1]
        link=musicLib.music[song] 
        webbrowser.open(link)  
    elif "news" in c.lower():
        r = requests.get(f"https://newsapi.org/v2/top-headlines?country=in&apiKey={newsapi}")
        if r.status_code == 200:
            # Parse the JSON response
            data = r.json()
            
            # Extract the articles
            articles = data.get('articles', [])
            
            # Print the headlines
            for article in articles:
                speak(article['title'])
            
                   
if __name__ == "__main__":
    speak("initializing friday.....")
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=1) 
    while True:
        r=sr.Recognizer()
# recognize speech....................................... 
        try:
            with sr.Microphone() as source:
                print("Listening... Say 'Friday' to activate.")
                audio = r.listen(source,timeout=2,phrase_time_limit=1)
            word=r.recognize_google(audio)
            if (word.lower()=="friday"):
                speak("how are you sweety") 
                print("recognizing command.......")
                #Listen for command
                with sr.Microphone() as source:
                    audio = r.listen(source,timeout=2,phrase_time_limit=1)
                command=r.recognize_google(audio) 
                processCommand(command)
                
        except Exception as e:
            print("Error; {0}".format(e))
'''Voice Assistant "Friday" | Python, SpeechRecognition, pyttsx3, Web Automation

Developed a Python-based voice assistant capable of recognizing commands and performing automated tasks.

Integrated SpeechRecognition API and pyttsx3 for real-time speech-to-text and text-to-speech interaction.

Implemented commands to open web applications (YouTube, LinkedIn, Facebook, Google) and play music via custom library integration.

Connected with the News API to fetch and narrate the latest headlines, enhancing assistant functionality.

Strengthened skills in Python automation, API integration, natural language processing basics, and event-driven programming.'''            