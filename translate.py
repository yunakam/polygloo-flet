import requests
import json
import os
from deepl import Translator

CONFIG_FILE = "config.json"
auth_key = ""
translator = None
source_languages = {}
target_languages = {}

# Ensure UTF-8 encoding for requests
requests.utils.DEFAULT_ENCODING = 'utf-8'

def load_config():
    global auth_key
    if os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, "r") as f:
            config = json.load(f)
            auth_key = config.get("auth_key", "")

def save_config(new_key):
    global auth_key
    auth_key = new_key
    with open(CONFIG_FILE, "w") as f:
        json.dump({"auth_key": auth_key}, f)

def is_valid_key(key):
    if not key:
        return False
    try:
        test_translator = Translator(key)
        test_translator.get_source_languages()
        return True
    except:
        return False

def update_translator():
    global translator, source_languages, target_languages
    if auth_key:
        translator = Translator(auth_key)
        source_languages = {x.name: x.code for x in translator.get_source_languages()}
        target_languages = {x.name: x.code for x in translator.get_target_languages()}

# Load the configuration when the module is imported
load_config()
