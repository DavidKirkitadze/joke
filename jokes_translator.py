import requests
from googletrans import Translator


def translate_to_russian(text):
    translator = Translator()
    translated = translator.translate(text, src='en', dest='ru')
    return translated.text

def get_joke(url):
    response = requests.get(url)
    response.raise_for_status()
    return response.json()

def main():
    url = "https://official-joke-api.appspot.com/random_joke"
    joke = get_joke(url)
    print(translate_to_russian (joke['setup']), translate_to_russian(joke['punchline']))

if __name__ == '__main__':
    main()