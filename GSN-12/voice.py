import threading
import logging
import speech_recognition as sr

from queue import Queue


class VoiceAssistant:

    def __init__(self, callback):

        # Store the function that receives
        # the recognized command
        self.callback = callback

        # Voice engine state
        self.running = False

        # Create speech recognizer
        self.recognizer = sr.Recognizer()

        # Create microphone
        self.microphone = sr.Microphone()

        # Voice recognition settings
        self.recognizer.pause_threshold = 1.0

        self.recognizer.non_speaking_duration = 0.5

        self.recognizer.phrase_threshold = 0.3

        self.recognizer.dynamic_energy_threshold = True

        self.recognizer.energy_threshold = 400

        # Command queue
        self.command_queue = Queue()

        # Background thread
        self.thread = None

        # Words that can activate GSN12
        self.wake_words = [
            "12",
            "twelve",
            "gsn",
            "gsn12",
            "assistant"
        ]

    def start(self):

        # Prevent multiple voice threads
        if self.running:
            return

        self.running = True

        # Create background listening thread
        self.thread = threading.Thread(
            target=self.listen_loop,
            daemon=True
        )

        self.thread.start()

    def listen_loop(self):

        print(
            "GSN12 Voice Engine Started"
        )

        logging.info(
            "GSN12 Voice Engine Started"
        )

        try:

            # Open microphone
            with self.microphone as source:

                print(
                    "Calibrating microphone..."
                )

                # Adjust microphone for background noise
                self.recognizer.adjust_for_ambient_noise(
                    source,
                    duration=2
                )

                print(
                    "Microphone calibrated."
                )

                print(
                    "Listening for GSN12..."
                )

                while self.running:

                    try:

                        # Listen for speech
                        audio = self.recognizer.listen(
                            source,
                            timeout=None,
                            phrase_time_limit=8
                        )

                        # Convert speech into text
                        text = self.recognizer.recognize_google(
                            audio,
                            language="en-IN"
                        )

                        # Clean recognized text
                        text = text.lower().strip()

                        print(
                            "Recognized:",
                            repr(text)
                        )

                        # Ignore empty speech
                        if text == "":
                            continue

                        # Check for wake word
                        command = self.extract_command(
                            text
                        )

                        # If command exists
                        if command:

                            print(
                                "GSN12 Command:",
                                command
                            )

                            # Send command to launcher
                            if self.callback:

                                self.callback(
                                    command
                                )

                    except sr.UnknownValueError:

                        # Speech could not be understood
                        continue

                    except sr.RequestError as e:

                        # Google speech recognition
                        # service could not be reached
                        print(
                            "Speech Recognition Error:",
                            e
                        )

                    except Exception as e:

                        print(
                            "Voice Error:",
                            e
                        )

        except Exception as e:

            print(
                "Microphone Error:",
                e
            )

    def listen_once(self):

        # Manual microphone mode
        # This is called when the user presses
        # the microphone button in the GUI

        def manual_listen():

            try:

                print(
                    "Manual microphone activated."
                )

                # Open microphone
                with self.microphone as source:

                    print(
                        "Adjusting microphone..."
                    )

                    # Small calibration
                    self.recognizer.adjust_for_ambient_noise(
                        source,
                        duration=1
                    )

                    print(
                        "Listening for command..."
                    )

                    # Listen for one command
                    audio = self.recognizer.listen(
                        source,
                        timeout=5,
                        phrase_time_limit=8
                    )

                # Convert speech into text
                text = self.recognizer.recognize_google(
                    audio,
                    language="en-IN"
                )

                # Clean recognized text
                text = text.lower().strip()

                print(
                    "Manual command:",
                    text
                )

                # Ignore empty command
                if text == "":
                    return

                # Send recognized command directly
                # to the GUI callback
                if self.callback:

                    self.callback(
                        text
                    )

            except sr.WaitTimeoutError:

                print(
                    "No speech detected."
                )

            except sr.UnknownValueError:

                print(
                    "Sorry, I could not understand you."
                )

            except sr.RequestError as e:

                print(
                    "Speech Recognition Error:",
                    e
                )

            except Exception as e:

                print(
                    "Manual Voice Error:",
                    e
                )

        # Run microphone listening in another thread
        # so that the GUI does not freeze
        threading.Thread(
            target=manual_listen,
            daemon=True
        ).start()

    def extract_command(self, text):

        # Split recognized speech into words
        words = text.split()

        # Check if there are any words
        if not words:
            return None

        # Store position of wake word
        wake_index = -1

        # Search for wake word
        for index, word in enumerate(words):

            # Remove simple punctuation
            clean_word = (
                word
                .replace(".", "")
                .replace(",", "")
                .replace("?", "")
                .replace("!", "")
            )

            # Check whether this word is a wake word
            if clean_word in self.wake_words:

                wake_index = index

                break

        # Wake word was not found
        if wake_index == -1:

            print(
                "Wake word not detected."
            )

            return None

        # Get everything after wake word
        command_words = words[
            wake_index + 1:
        ]

        # Convert command words back into a sentence
        command = " ".join(
            command_words
        ).strip()

        # Wake word detected but no command
        if command == "":

            print(
                "Wake word detected."
            )

            print(
                "Waiting for command..."
            )

            return None

        return command

    def stop(self):

        # Stop the background voice engine
        self.running = False

        print(
            "GSN12 Voice Engine Stopped."
        )