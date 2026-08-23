import customtkinter as ctk

from command_handler import AutomationCommandHandler
from speech import Speech


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class GSN12GUI:

    def __init__(self, voice):

        # Store the voice assistant
        # This allows the GUI to communicate with voice.py
        self.voice = voice

        # Create the assistant window
        self.window = ctk.CTk()

        self.window.title(
            "GSN12 Assistant"
        )

        self.window.geometry(
            "500x350"
        )

        # Create the command handler
        # This handles commands such as:
        # open google
        # open vscode
        # time
        # save note
        self.command_handler = AutomationCommandHandler()

        # Create the text-to-speech system
        # This allows GSN12 to speak responses
        self.speech = Speech()

        # Create all GUI widgets
        self.create_widgets()

    def update_status(self, text):

        # Update the current assistant status
        self.status_label.configure(
            text=f"Status : {text}"
        )

    def add_message(self, message):

        # Add a message to the output box
        self.output_box.insert(
            "end",
            message + "\n"
        )

        # Automatically scroll to the latest message
        self.output_box.see(
            "end"
        )

    def process_voice_command(self, command):

        # Receive a command from the voice assistant

        # Display the user's voice command
        self.add_message(
            "You: " + command
        )

        # Clear the command input box
        self.command_entry.delete(
            0,
            "end"
        )

        # Put the voice command into the input box
        self.command_entry.insert(
            0,
            command
        )

        # Update status while processing
        self.update_status(
            "Processing..."
        )

        try:

            # Send the command to the command handler
            response = self.command_handler.handle(
                command
            )

            # Display GSN12's response
            self.add_message(
                "GSN12: " + response
            )

            # Speak GSN12's response
            self.speech.speak(
                response
            )

        except Exception as e:

            # Handle unexpected command errors
            response = (
                f"Sorry, I could not process "
                f"that command. Error: {e}"
            )

            # Display the error
            self.add_message(
                "GSN12: " + response
            )

            # Speak the error
            self.speech.speak(
                response
            )

        # Return the assistant to ready state
        self.update_status(
            "Ready"
        )

    def create_widgets(self):

        # Create status label
        self.status_label = ctk.CTkLabel(
            self.window,
            text="Status : Idle",
            font=("Arial", 14, "bold")
        )

        self.status_label.pack(
            pady=10
        )

        # Create assistant output box
        self.output_box = ctk.CTkTextbox(
            self.window,
            width=460,
            height=200
        )

        self.output_box.pack(
            padx=20,
            pady=10
        )

        # Display startup messages
        self.add_message(
            "Welcome to GSN12!"
        )

        self.add_message(
            "Assistant Ready..."
        )

        # Create bottom control frame
        self.control_frame = ctk.CTkFrame(
            self.window
        )

        self.control_frame.pack(
            fill="x",
            padx=20,
            pady=10
        )

        # Create command input box
        self.command_entry = ctk.CTkEntry(
            self.control_frame,
            placeholder_text="Ask GSN12...",
            width=300
        )

        self.command_entry.pack(
            side="left",
            padx=5
        )

        # Pressing Enter executes the command
        self.command_entry.bind(
            "<Return>",
            lambda event: self.execute_command()
        )

        # Create execute button
        self.execute_button = ctk.CTkButton(
            self.control_frame,
            text="▶",
            width=50,
            command=self.execute_command
        )

        self.execute_button.pack(
            side="left",
            padx=5
        )

        # Create microphone button
        self.mic_button = ctk.CTkButton(
            self.control_frame,
            text="🎤",
            width=50,
            command=self.start_manual_voice
        )

        self.mic_button.pack(
            side="left",
            padx=5
        )

    def start_manual_voice(self):

        # Update the GUI status
        self.update_status(
            "Listening..."
        )

        # Display microphone status
        self.add_message(
            "GSN12: Listening..."
        )

        # Start manual voice recognition
        # voice.py will provide the recognized command
        self.voice.listen_once()

    def execute_command(self):

        # Get the command entered by the user
        command = self.command_entry.get().strip()

        # Do nothing if the input is empty
        if command == "":
            return

        # Display the user's command
        self.add_message(
            "You: " + command
        )

        # Clear the command input box
        self.command_entry.delete(
            0,
            "end"
        )

        # Update the assistant status
        self.update_status(
            "Processing..."
        )

        try:

            # Send the command to the command handler
            response = self.command_handler.handle(
                command
            )

            # Display GSN12's response
            self.add_message(
                "GSN12: " + response
            )

            # Speak GSN12's response
            self.speech.speak(
                response
            )

        except Exception as e:

            # Handle unexpected errors
            response = (
                f"Sorry, I could not process "
                f"that command. Error: {e}"
            )

            # Display the error
            self.add_message(
                "GSN12: " + response
            )

            # Speak the error
            self.speech.speak(
                response
            )

        # Return the assistant to ready state
        self.update_status(
            "Ready"
        )

    def show(self):

        # Display the assistant window
        self.window.deiconify()

    def hide(self):

        # Hide the assistant window
        self.window.withdraw()

    def close(self):

        # Stop the voice assistant
        if self.voice:

            self.voice.stop()

        # Destroy the GUI window
        self.window.destroy()

    def run(self):

        # Start the GUI event loop
        self.window.mainloop()