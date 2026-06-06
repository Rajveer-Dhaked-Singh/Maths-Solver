import speech_recognition as sr
import pyttsx3
from chatbot import chatbot   # Your chatbot function

# Initialize TTS engine
engine = pyttsx3.init()

engine.setProperty("rate", 160)
engine.setProperty("volume", 1.0)


def speak(text):
    print(f"\nAI: {text}")

    engine.say(text)
    engine.runAndWait()


def listen():
    recognizer = sr.Recognizer()

    try:
        with sr.Microphone() as source:

            print("\nListening...")

            recognizer.adjust_for_ambient_noise(
                source,
                duration=1
            )

            audio = recognizer.listen(
                source,
                timeout=10,
                phrase_time_limit=15
            )

        print("Recognizing...")

        query = recognizer.recognize_google(audio)

        print(f"User: {query}")

        return query

    except sr.WaitTimeoutError:
        return None

    except sr.UnknownValueError:
        speak("Sorry, I could not understand.")
        return None

    except sr.RequestError:
        speak("Speech recognition service unavailable.")
        return None

    except Exception as e:
        print(e)
        return None


def main():

    speak("Supreme Court Assistant started.")

    while True:

        query = listen()

        if query is None:
            continue

        if query.lower() in [
            "exit",
            "quit",
            "stop",
            "bye"
        ]:
            speak("Goodbye.")
            break

        try:

            answer = chatbot(query)

            if isinstance(answer, dict):
                answer = str(answer)

            speak(answer)

        except Exception as e:

            print(e)

            speak("Sorry, an error occurred.")


if __name__ == "__main__":
    main()