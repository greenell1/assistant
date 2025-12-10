# import speech_recognition as sr  # pip install SpeechRecognition
# import webbrowser  # just needed to import
# import pyaudio  # pip install pyaudio
# import pyttsx3  # pip install pyttsx3
# import google
# import google.cloud

# # Speech Recognizer Variable
# recognizer = sr.Recognizer()  # Function in sr to recognize audio for further manipulations 

# # Pyttsx3 initialization
# '''
# 3 major steps :
# 1. Initialization
# 2. say()
# 3. run and wait 
# '''
# engine = pyttsx3.init()

# def speak(text):
#     engine.say(text)
#     engine.runAndWait()

# def process(command):
#     pass

# while True:  # An infinite loop to keep listening.
#     '''
#     We are using try and Except in order to handle our errors etc
#     '''
#     try:
#         speak("Initializing....")
#         with sr.Microphone() as source:
#             speak("Listening...")
#             print("Listening...")
#             audio = recognizer.listen(source, timeout=2, phrase_time_limit=4)  
#             # It listens and only recognizes the audio
#             wake_word = recognizer.recognize_google(audio).lower()  # type: ignore
#             # You can say it is actually processing the recognized audio
#             print(wake_word)

#     except sr.UnknownValueError:
#         print("Unknown voice")

#     except sr.WaitTimeoutError:
#         print("Time out!")

#     except Exception as e:
#         print(f"Error occurred: {e}")



# import speech_recognition as sr
# import pyaudio
# import pyttsx3 # converts text to speech
# import webbrowser

# # Initialize recognizer and engine
# recognizer = sr.Recognizer()
# engine = pyttsx3.init('sapi5')

# def speak(text):
#     engine.say(text)
#     engine.runAndWait()

# def process(command):
#     command = command.lower()
#     if command.lower() == "youtube":
#         speak("opening youtube")
#         webbrowser.open("https://www.youtube.com/")
    
#     elif command == "facebook":
#         speak("opening facebook")
#         webbrowser.open("https://www.facebook.com/login.php/")
    
#     elif command == "google":
#         speak("opening google")
#         webbrowser.open("https://www.google.com/")

#     elif command == "zoom":
#         speak("opening zoom")
#         webbrowser.open("https://zoom.us/join")
    
#     elif command == "chat gpt":
#          speak("opening chat gpt")
#          webbrowser.open("https://chatgpt.com/")
                         
#     """Add your command processing logic here"""
#     speak(f"You said: {command}")

# def listen_for_command():
    
#     try:
#         with sr.Microphone() as source:
#             recognizer.adjust_for_ambient_noise(source)
#             print("Listening...")
#             speak("Listening...")
            
#             audio = recognizer.listen(source, timeout=3, phrase_time_limit=5)
#             wake_word = recognizer.recognize_google(audio).lower()
#             # print("Recognized:", text)
#             # return text
        
#         if wake_word == "hello":
#             speak("I am active")
#             print("Speak for command")
#             with sr.Microphone() as source:
#                 global command
#                 audio = recognizer.listen(source, timeout=3, phrase_time_limit=5)
#                 command = recognizer.recognize_google(audio).lower()
# Recognizer()
# engine = pyttsx3.init('sapi5')
#         process(command)


#     except sr.WaitTimeoutError:
#         print("Timeout: No speech detected")
#     except sr.UnknownValueError:
#         print("Could not understand the audio")
#     except Exception as e:
#         print(f"Error: {e}")
    
#     return None

# # Main program loop
# speak("Voice assistant is now active.")

# while True:
#     listen = listen_for_command()
    

from client2 import ask_groq
import speech_recognition as sr
import pyaudio
import pyttsx3
import webbrowser

recognizer = sr.Recognizer()
engine = pyttsx3.init('sapi5')

def speak(text):
    engine.say(text)
    engine.runAndWait()

def process(command:str):

    command = command.lower()

    

    if "open" in command:

        if  "youtube" in command:

            speak("opening youtube")

            webbrowser.open("https://www.youtube.com/")

    elif "play" in command:

        speak("Listening for music command")

        print("Listening for music command...")

        

        with sr.Microphone() as source:

            audio = recognizer.listen(source , timeout=3, phrase_time_limit=4 )

            music = recognizer.recognize_google(audio).lower() #type: ignore

        link = f"https://www.youtube.com/results?search_query={music.replace(' ','+')}"

        webbrowser.open(link)

    

    else:

        speak("AI is answering .... ")

        ask_groq(command)


def listen_for_command():
    try:
        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(source)
            print("Listening for wake word...")
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)

        wake_word = recognizer.recognize_google(audio).lower()
        print("Wake word heard:", wake_word)

        if wake_word == "hello":
            speak("I am active. Say your command.")
            print("Listening for command...")
            with sr.Microphone() as source:
                audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
                command = recognizer.recognize_google(audio).lower()
                print("Command:", command)
                process(command)

        else:
            print("Wake word not detected.")

    except sr.WaitTimeoutError:
        print("Timeout: No speech detected")
    except sr.UnknownValueError:
        print("Could not understand the audio")
    except Exception as e:
        print(f"Error: {e}")

speak("Voice assistant is now active.")

while True:
    listen_for_command()
