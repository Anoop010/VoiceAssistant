import sys
import pyautogui
import pyttsx3
import datetime
import speech_recognition as sr
import wikipedia
import webbrowser
import os
import pyjokes
import ecapture as ec
import psutil
import urllib.request
import cv2
import numpy as np
import json
from urllib.request import urlopen
from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtCore import QTime, QTimer, QDate, Qt
from PyQt5.QtGui import QMovie
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtWidgets import *
from PyQt5.uic import loadUiType
from gui import *


engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
#  print(voices[0].id)
engine.setProperty('voice', voices[0].id)


def speak(audio):
    engine.say(audio)
    engine.runAndWait()


def wish_me():
    hour = datetime.datetime.now().hour
    if 0 <= hour < 12:
        speak("good morning!")
    elif 12 <= hour < 17:
        speak("good afternoon!")
    else:
        speak("good evening!")
    speak("I am Alpha. how may i help you")

class MainThread(QThread):
    def __init__(self):
        super(MainThread,self).__init__()

    def run(self) :
        self.task_execution()


    def take_command(self):
        r = sr.Recognizer()
        with sr.Microphone() as source:
            print("Listening......")
            r.pause_threshold = 1
            r.energy_threshold = 3000
            audio = r.listen(source)

        try:
            print("Recognising...")
            query = r.recognize_google(audio)
            print("User said: ", query)

        except Exception as e:
            print(e)
            print("Say that again please......")
            return "None"
        return query


    def task_execution(self):
        wish_me()
        while True:
            self.query = self.take_command().lower()
            if 'wikipedia' in self.query:
                speak("Searching Wikipedia...")
                self.query = self.query.replace("wikipedia", "")
                result = wikipedia.summary(self.query, sentences=2)
                print(f"According to Wikipedia")
                print(result)
                speak(result)

            elif 'open youtube' in self.query:
                speak("opening youtube ")
                webbrowser.open("youtube.com")

            elif 'open gmail' in self.query:
                speak("sure, here is your gmail")
                webbrowser.open("gmail.com")

            elif 'open google' in self.query:
                speak("opening google")
                webbrowser.open("google.com")

            elif 'open stackoverflow' in self.query:
                speak("opening stackoverflow")
                webbrowser.open("stackoverflow.com")

            elif 'play music' in self.query or 'play song' in self.query:
                speak("here is your favourite playlist")
                music_dir = "D:\\song"
                song = os.listdir(music_dir)
                print(song)
                os.startfile(os.path.join(music_dir, song[0]))

            elif 'the time' in self.query:
                strTime = datetime.datetime.now().strftime("%H:%M:%S")
                speak(f"Sir, the time is {strTime}")

            elif 'open vs code' in self.query:
                speak("opening VS code")
                codePath = "C:\\Users\\CORTANA\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe"
                os.startfile(codePath)

            elif 'open brave' in self.query:
                speak("opening Brave browser")
                codePath = "C:\\Program Files\\BraveSoftware\\Brave-Browser\\Application\\brave.exe"
                os.startfile(codePath)

            elif 'open pycharm' in self.query:
                speak("here is your pycharm")
                codePath = "C:\\Program Files\\JetBrains\\PyCharm Community Edition 2021.2.3\\bin\\pycharm64.exe"
                os.startfile(codePath)

            elif "how are you" in self.query:
                speak("I'm fine, getting enough energy to survive. what about you")

            elif "i love you" in self.query:
                speak("It's hard to understand")

            elif 'search' in self.query or 'play' in self.query:
                self.query = self.query.replace("search", "")
                self.query = self.query.replace("play", "")
                url = f"https://www.google.com/search?q={self.query}"
                speak("here is your required result")
                webbrowser.open(url)

            elif "who made you" in self.query or "who created you" in self.query:
                speak("I have been created by Anoop.")

            elif 'joke' in self.query:
                speak(pyjokes.get_joke())

            elif "where is" in self.query:
                self.query = self.query.replace("where is", "")
                location = self.query
                speak("here is the map for")
                speak(location)
                webbrowser.open("https://www.google.nl/maps/place/" + location + "")

            elif "take a photo" in self.query:
                speak("taking a photo ")
                ec.capture(0, " Camera ", "img.jpg")

            elif 'battery status' in self.query:
                battery = psutil.sensors_battery()
                percent = battery.percent
                speak(f"sir, system has {percent} percent battery")
                if percent < 20:
                    speak("please plug in the charger")
                else:
                    speak("no need to worry")

            elif 'volume up' in self.query:
                pyautogui.press("volumeup")

            elif 'volume down' in self.query:
                pyautogui.press("volumedown")

            elif 'mute volume' in self.query or 'mute' in self.query:
                pyautogui.press("volumemute")

            elif 'open mobile camera' in self.query:
                speak("capturing video from your mobile camera")
                Url = "http://192.168.43.1:8080/shot.jpg"
                while True:
                    img_arr = np.array(bytearray(urllib.request.urlopen(Url).read()), dtype=np.uint8)
                    img = cv2.imdecode(img_arr, -1)
                    cv2.imshow('IPWebcam', img)
                    q = cv2.waitKey(1)
                    if q == ord("q"):
                        break

                cv2.destroyAllWindows()

            elif 'calculate' in self.query:
                try:
                    self.query = self.query.replace('calculate', "")
                    num = self.query.split()
                    a = float(num[0])
                    operator = num[1]
                    b = float(num[2])
                    if operator == '+':
                        print(f"the result is {a + b}")
                        speak(f"the result is {a+b}")
                    elif operator == '-':
                        print(f"the result is {a - b}")
                        speak(f"the result is {a-b}")
                    elif operator == 'x':
                        print(f"the result is {a * b}")
                        speak(f"the result is {a*b}")
                    elif operator == '/':
                        print(f"the result is {a/b}")
                        speak(f"the result is {a/b}")
                except:
                    speak("sorry, i can't understand please say that again")

            elif 'news' in self.query:

                try:
                    jsonObj = urlopen("https://newsapi.org/v1/articles?source=bbc-news&sortBy=top&apiKey=4dbc17e007ab436fb66416009dfb59a8")
                    data = json.load(jsonObj)
                    i = 1

                    speak('here are some top news from bbc news')
                    print('''=============== BBC - NEWS ============''' + '\n')

                    for item in data['articles']:
                        print(str(i) + '. ' + item['title'] + '\n')
                        print(item['description'] + '\n')
                        speak(str(i) + '. ' + item['title'] + '\n')
                        i += 1
                except Exception as e:

                    print(str(e))

            elif 'alpha stop' in self.query or 'alpha quit' in self.query or 'alpha exit' in self.query:
                speak('ok sir, terminating the system. ')
                break

startExecution = MainThread()

class Main(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.pushButton.clicked.connect(self.startTask)
        self.ui.pushButton_2.clicked.connect(self.close)

    def startTask(self):
        self.ui.movie = QtGui.QMovie("spheres-motion-for-ai-product-design-by-gleb-large.gif")
        self.ui.label.setMovie(self.ui.movie)
        self.ui.movie.start()
        self.ui.movie = QtGui.QMovie("00545cb7179c504433d4c8f5e845f286.gif")
        self.ui.label_2.setMovie(self.ui.movie)
        self.ui.movie.start()
        self.ui.movie = QtGui.QMovie("9e759fd37ccd98da121b670249f34afa.gif")
        self.ui.label_4.setMovie(self.ui.movie)
        self.ui.movie.start()
        timer = QTimer(self)
        timer.timeout.connect(self.showTime)
        timer.start(1000)
        startExecution.start()

    def showTime(self):
        current_time = QTime.currentTime()
        current_date = QDate.currentDate()
        label_time = current_time.toString('hh:mm:ss')
        label_date = current_date.toString(Qt.ISODate)
        self.ui.textBrowser.setText(label_time)
        self.ui.textBrowser_2.setText(label_date)


app = QApplication(sys.argv)
alpha = Main()
alpha.show()
exit(app.exec_())
