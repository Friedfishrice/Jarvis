import os
import eel
from backend.features import *
from backend.command import *

eel.init("frontend")

# Remove this line - it's called too early
# playAssistantSound()

os.system('start chrome.exe --app="http://127.0.0.1:8000/index.html"')
eel.start("index.html", mode=None, host="localhost", block=True)

