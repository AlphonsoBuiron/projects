#credits: Aronnax Flint and Alphonso Buiron


# kivy imports

from kivy.app import App
from kivy.metrics import dp
from kivy.uix.widget import Widget
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.anchorlayout import AnchorLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.stacklayout import StackLayout
from kivy.uix.relativelayout import RelativeLayout
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.properties import StringProperty
from kivy.lang import Builder

from kivy.clock import Clock

import time

from bough import runBough

class BoughScreen(Screen):
    your_time = StringProperty()
    def __init__(self,**kwargs):
        super(BoughScreen, self).__init__(**kwargs)
        Clock.schedule_interval(self.set_time, 0.5)
    
    def set_time(self, dt):
        self.your_time = time.strftime('%H:%M')

    def activateBough(self):
        runBough()

build_kv = Builder.load_file('projectBoughApp.kv')

class projectBoughApp(App):
    def build(self):
        return build_kv

if __name__ == '__main__':
    projectBoughApp().run()