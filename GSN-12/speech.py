import pyttsx3
import threading


class Speech:

    def __init__(self):

        # Create the text-to-speech engine
        try:
            self.engine = pyttsx3.init()

        except Exception as e:
            print(
                "Speech Engine Error:",
                e
            )

            self.engine = None

        # Set the speaking speed
        if self.engine:
            self.engine.setProperty(
                "rate",
                170
            )

        # Set the speaking volume
        if self.engine:
            self.engine.setProperty(
                "volume",
                1.0
            )

        # Create a lock
        # This prevents multiple speech commands
        # from running at the same time
        self.lock = threading.Lock()

    def speak(self, text):

        # Check whether there is anything to speak
        if not text:
            return

        # Convert the response to string
        text = str(text)

        # Create a separate thread for speech
        speech_thread = threading.Thread(
            target=self._speak,
            args=(text,),
            daemon=True
        )

        # Start the speech thread
        speech_thread.start()

    def _speak(self, text):

        # Allow only one speech operation at a time
        with self.lock:

            # Check whether the speech engine exists
            if self.engine is None:
                print(
                    "Speech engine is not available."
                )

                return

            try:

                # Send text to the speech engine
                self.engine.say(
                    text
                )

                # Wait until the text has been spoken
                self.engine.runAndWait()

            except Exception as e:

                print(
                    "Text-to-Speech Error:",
                    e
                )

    def stop(self):

        # Stop the current speech
        if self.engine is None:
            return

        try:

            self.engine.stop()

        except Exception as e:

            print(
                "Speech Stop Error:",
                e
            )

if __name__ == "__main__":

    speech = Speech()

    speech.speak(
        "Hello. I am GSN12."
    )

    input(
        "Press Enter to exit..."
    )