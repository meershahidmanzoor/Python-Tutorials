import kivy
from kivy.app import App
from kivy.core import text
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput

    
class  myapp(App):

    def build(self):
        return Label(text="This is my application") 


if __name__=="__main__":
    myapp().run()