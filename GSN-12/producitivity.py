import os
import subprocess
import platform

from datetime import datetime
from pathlib import Path

import pyautogui
import pyperclip


class ProductivityTools:

    def __init__(self):

        # Get the directory where this Python file exists
        self.base_directory = Path(
            __file__
        ).parent

        # Create the main data directory
        self.data_directory = (
            self.base_directory / "data"
        )

        self.data_directory.mkdir(
            exist_ok=True
        )

        # File used to store notes
        self.notes_file = (
            self.data_directory / "notes.txt"
        )

        # Folder used to store screenshots
        self.screenshot_directory = (
            self.data_directory / "screenshots"
        )

        self.screenshot_directory.mkdir(
            exist_ok=True
        )

    def create_note(self, note):

        # Check whether the note is empty
        if note.strip() == "":
            return "The note cannot be empty."

        try:

            # Get current date and time
            current_time = datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )

            # Create the note entry
            note_entry = (
                f"[{current_time}] {note}\n"
            )

            # Add the note to notes.txt
            with open(
                self.notes_file,
                "a",
                encoding="utf-8"
            ) as file:

                file.write(
                    note_entry
                )

            return "Note saved successfully."

        except Exception as e:

            return (
                f"Could not save note: {e}"
            )

    def read_notes(self):

        # Check whether notes file exists
        if not self.notes_file.exists():

            return "There are no saved notes."

        try:

            # Read all notes
            with open(
                self.notes_file,
                "r",
                encoding="utf-8"
            ) as file:

                notes = file.read().strip()

            # Check if there are no notes
            if notes == "":

                return "There are no saved notes."

            return notes

        except Exception as e:

            return (
                f"Could not read notes: {e}"
            )

    def take_screenshot(self):

        try:

            # Generate timestamp
            timestamp = datetime.now().strftime(
                "%Y%m%d_%H%M%S"
            )

            # Create screenshot filename
            screenshot_file = (
                self.screenshot_directory
                / f"screenshot_{timestamp}.png"
            )

            # Take screenshot
            screenshot = pyautogui.screenshot()

            # Save screenshot
            screenshot.save(
                screenshot_file
            )

            return (
                f"Screenshot saved at: "
                f"{screenshot_file}"
            )

        except Exception as e:

            return (
                f"Could not take screenshot: {e}"
            )

    def get_clipboard(self):

        try:

            # Get text from clipboard
            clipboard_text = pyperclip.paste()

            # Check if clipboard is empty
            if clipboard_text == "":

                return "Clipboard is empty."

            return (
                f"Clipboard: {clipboard_text}"
            )

        except Exception as e:

            return (
                f"Could not read clipboard: {e}"
            )

    def set_clipboard(self, text):

        # Check whether text is empty
        if text.strip() == "":

            return (
                "Clipboard text cannot be empty."
            )

        try:

            # Copy text to clipboard
            pyperclip.copy(
                text
            )

            return (
                "Text copied to clipboard."
            )

        except Exception as e:

            return (
                f"Could not copy text: {e}"
            )

    def create_folder(self, folder_path):

        # Check whether folder path is empty
        if folder_path.strip() == "":

            return (
                "Folder path cannot be empty."
            )

        try:

            # Convert path to Path object
            path = Path(
                folder_path
            )

            # Create folder
            path.mkdir(
                parents=True,
                exist_ok=True
            )

            return (
                f"Folder created: "
                f"{path}"
            )

        except Exception as e:

            return (
                f"Could not create folder: {e}"
            )

    def create_file(self, file_path):

        # Check whether file path is empty
        if file_path.strip() == "":

            return (
                "File path cannot be empty."
            )

        try:

            # Convert path to Path object
            path = Path(
                file_path
            )

            # Create parent folders if necessary
            if path.parent:

                path.parent.mkdir(
                    parents=True,
                    exist_ok=True
                )

            # Create file
            path.touch(
                exist_ok=True
            )

            return (
                f"File created: "
                f"{path}"
            )

        except Exception as e:

            return (
                f"Could not create file: {e}"
            )

    def open_path(self, path):

        # Check whether path is empty
        if path.strip() == "":

            return "Path cannot be empty."

        try:

            # Convert to Path object
            target = Path(
                path
            ).expanduser()

            # Check whether path exists
            if not target.exists():

                return (
                    f"Path does not exist: "
                    f"{path}"
                )

            # Detect operating system
            system = platform.system()

            if system == "Windows":

                os.startfile(
                    str(target)
                )

            elif system == "Darwin":

                subprocess.Popen(
                    [
                        "open",
                        str(target)
                    ]
                )

            elif system == "Linux":

                subprocess.Popen(
                    [
                        "xdg-open",
                        str(target)
                    ]
                )

            else:

                return (
                    "Unsupported operating system."
                )

            return (
                f"Opened: {target}"
            )

        except Exception as e:

            return (
                f"Could not open path: {e}"
            )


if __name__ == "__main__":

    # Create ProductivityTools object
    productivity = ProductivityTools()

    # Test note creation
    print(
        productivity.create_note(
            "Testing GSN12 productivity tools."
        )
    )

    # Test reading notes
    print(
        productivity.read_notes()
    )

    # Test screenshot
    print(
        productivity.take_screenshot()
    )

    # Test clipboard
    print(
        productivity.set_clipboard(
            "GSN12 Clipboard Test"
        )
    )

    print(
        productivity.get_clipboard()
    )

    # Test folder creation
    print(
        productivity.create_folder(
            "GSN12_Test_Folder"
        )
    )

    # Test file creation
    print(
        productivity.create_file(
            "GSN12_Test_Folder/test.txt"
        )
    )