#credits: Aronnax Flint and Alphonso Buiron

#O(nline) A(gent) Bough

import unittest
from ollama import chat
import os
import random

import speech_recognition as sr
from speech_recognition.recognizers import google
import pyttsx3
import time
import datetime
import pyaudio

import elevenlabs
from elevenlabs.client import ElevenLabs
from elevenlabs import play


client = ElevenLabs(api_key = "API") #f*ck off f*ckers

def speak(text):
    audio = client.text_to_speech.convert(
    text=text,
    voice_id= "IKne3meq5aSn9XLyUdCD",    #"JBFqnCBsd6RMkjVDRZzb"
    model_id="eleven_multilingual_v2",
    output_format="mp3_44100_128",
    )
    play(audio,notebook=False, use_ffmpeg=False)


def wishMeHour():
    hour = datetime.datetime.now().hour

    if hour>=0 and hour<6:
        speak('Good uuuhh, ... so early?')

    elif hour>=6 and hour<12:
        speak('Good Morning!')

    elif hour>=12 and hour<18:
        speak('Good Afternoon')

    elif hour>=18 and hour<10:
        speak('Good Evening')

    else:
        speak('Good Night, so late awake?')


def takeCommand():
    r = sr.Recognizer()
    mic = sr.Microphone()

    with mic as source:
        r.adjust_for_ambient_noise(source, duration = 2)
        print('I\'m listening to you...')
        audio = r.listen(source)
    try:
        statement = r.recognize_google_cloud(audio,language='en-in').lower
        print('You/user said:', statement)
        return statement

    except Exception as e:
        speak('I didn\'t hear you, could you please say that again?')
        return takeCommand()


class LlamaChat:
  def get_response(self, messages):
    response = chat(
        model = OLLAMA_MODEL,
        messages = messages,
    )
    return response.message.content 

OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2")
  
def runBough():
  
    wishMeHour()

    greetings = ['Hello','Hi','Hey','Howdy']
    goodbyes = ['Goodbye','Bye','Bye bye','See ya','See you later','exit','quit']

    speak(random.choice(greetings))
    print(random.choice(greetings))
    print("Llama LLM Chat - Type 'exit' to quit.")

    chat = LlamaChat()
    messages = []

    while True:
        #user_input = input("\nYou: ")
        user_input = takeCommand().lower()
        print(f"user: {user_input}")

        if user_input in goodbyes:
            speak("\nExiting."+random.choice(goodbyes))
            print("\nExiting."+random.choice(goodbyes))
        break

    messages.append({"role": "user", "content": user_input})
    response = chat.get_response(messages)
    messages.append({"role": "assistant", "content": response})
    
    print(70*'~')

    speak(response)
    print(f"Llama: {response}")

if __name__ == "__main__":
  runBough()