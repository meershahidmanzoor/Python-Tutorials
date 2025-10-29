import json
import requests
from win32com.client import Dispatch
# Speak Function->Copy & paste
def speak(str):
    #define voice
    speak = Dispatch('SAPI.Spvoice')
    speak.Speak(str)

speak("Today's Headlines By Shahid from Walchand Institue of Technology Solapur Let's Start ")
# URL of Website
url = "https://newsdata.io/api/1/news?apikey=pub_4183ce2171beb7bd95973319e6f383f797c6&q=hindustan%20times&country=in&language=en,hi&category=health "
# Requesting Data from Website->News Api
news_py = requests.get(url).text
# converting json into python
news_json = json.loads(news_py)
#getting list of news
news_list = news_json['results']
# print(news_list)
#speak headlines only
for headline in news_list:
    speak(headline['title'])
    speak("Next News")
speak("Thank you Good Night")
