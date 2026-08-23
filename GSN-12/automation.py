import os
import subprocess
import webbrowser
import platform

from pathlib import Path
from urllib.parse import quote
from datetime import datetime


class Automation:

    def __init__(self):
        # Create a folder for storing screenshots
        self.screenshot_folder = Path("screenshots")

        # Create the folder if it does not already exist
        self.screenshot_folder.mkdir(
            exist_ok=True
        )

    # Application automation

    def open_vscode(self):
        # Open Visual Studio Code
        try:
            subprocess.Popen(
                ["code"],
                shell=True
            )

            return "Opening VS Code..."

        except Exception as e:
            return (
                f"Could not open VS Code: {e}"
            )

    def open_notepad(self):
        # Open Windows Notepad
        try:
            subprocess.Popen(
                ["notepad.exe"]
            )

            return "Opening Notepad..."

        except Exception as e:
            return (
                f"Could not open Notepad: {e}"
            )

    def open_calculator(self):
        # Open Windows Calculator
        try:
            subprocess.Popen(
                ["calc.exe"]
            )

            return "Opening Calculator..."

        except Exception as e:
            return (
                f"Could not open Calculator: {e}"
            )

    def open_file_explorer(self):
        # Open Windows File Explorer
        try:
            home_folder = os.path.expanduser("~")

            os.startfile(
                home_folder
            )

            return "Opening File Explorer..."

        except Exception as e:
            return (
                f"Could not open File Explorer: {e}"
            )

    def open_jupyter(self):
        # Open Jupyter Notebook
        try:
            subprocess.Popen(
                [
                    "jupyter",
                    "notebook"
                ],
                shell=True
            )

            return (
                "Opening Jupyter Notebook..."
            )

        except Exception as e:
            return (
                f"Could not open Jupyter Notebook: {e}"
            )

    # Browser automation

    def open_google(self):
        # Open the Google homepage
        try:
            webbrowser.open(
                "https://www.google.com"
            )

            return "Opening Google..."

        except Exception as e:
            return (
                f"Could not open Google: {e}"
            )

    def open_chatgpt(self):
        # Open ChatGPT in the default browser
        try:
            webbrowser.open(
                "https://chatgpt.com"
            )

            return "Opening ChatGPT..."

        except Exception as e:
            return (
                f"Could not open ChatGPT: {e}"
            )

    def open_whatsapp(self):
        # Open WhatsApp Web
        try:
            webbrowser.open(
                "https://web.whatsapp.com"
            )

            return "Opening WhatsApp Web..."

        except Exception as e:
            return (
                f"Could not open WhatsApp: {e}"
            )

    def open_youtube(self):
        # Open YouTube
        try:
            webbrowser.open(
                "https://www.youtube.com"
            )

            return "Opening YouTube..."

        except Exception as e:
            return (
                f"Could not open YouTube: {e}"
            )

    def google_search(self, query):
        # Search Google using the text provided by the user

        if not query:
            return (
                "Please provide something "
                "to search."
            )

        try:
            # Convert the search text into a URL-safe format
            encoded_query = quote(
                query
            )

            # Create the Google search URL
            search_url = (
                "https://www.google.com/search?q="
                + encoded_query
            )

            # Open the search URL
            webbrowser.open(
                search_url
            )

            return (
                f"Searching Google for: "
                f"{query}"
            )

        except Exception as e:
            return (
                f"Google search failed: {e}"
            )

    def youtube_search(self, query):
        # Search YouTube using the text provided by the user

        if not query:
            return (
                "Please provide something "
                "to search."
            )

        try:
            # Convert the search text into a URL-safe format
            encoded_query = quote(
                query
            )

            # Create the YouTube search URL
            search_url = (
                "https://www.youtube.com/results?search_query="
                + encoded_query
            )

            # Open the search URL
            webbrowser.open(
                search_url
            )

            return (
                f"Searching YouTube for: "
                f"{query}"
            )

        except Exception as e:
            return (
                f"YouTube search failed: {e}"
            )

    # File and folder automation

    def open_downloads(self):
        # Open the Windows Downloads folder
        try:
            downloads = (
                Path.home()
                / "Downloads"
            )

            os.startfile(
                downloads
            )

            return "Opening Downloads..."

        except Exception as e:
            return (
                f"Could not open Downloads: {e}"
            )

    def open_desktop(self):
        # Open the Windows Desktop folder
        try:
            desktop = (
                Path.home()
                / "Desktop"
            )

            os.startfile(
                desktop
            )

            return "Opening Desktop..."

        except Exception as e:
            return (
                f"Could not open Desktop: {e}"
            )

    def open_documents(self):
        # Open the Windows Documents folder
        try:
            documents = (
                Path.home()
                / "Documents"
            )

            os.startfile(
                documents
            )

            return "Opening Documents..."

        except Exception as e:
            return (
                f"Could not open Documents: {e}"
            )

    def create_folder(self, folder_name):
        # Create a new folder
        if not folder_name:
            return (
                "Please provide a folder name."
            )

        try:
            folder = Path(
                folder_name
            )

            # Create the folder and any required parent folders
            folder.mkdir(
                parents=True,
                exist_ok=True
            )

            return (
                f"Folder '{folder_name}' "
                f"created successfully."
            )

        except Exception as e:
            return (
                f"Could not create folder: {e}"
            )

    def create_file(self, file_name):
        # Create a new empty file
        if not file_name:
            return (
                "Please provide a file name."
            )

        try:
            file = Path(
                file_name
            )

            # Create parent folders if they don't exist
            file.parent.mkdir(
                parents=True,
                exist_ok=True
            )

            # Create the file
            file.touch(
                exist_ok=True
            )

            return (
                f"File '{file_name}' "
                f"created successfully."
            )

        except Exception as e:
            return (
                f"Could not create file: {e}"
            )

    # Screenshot automation

    def take_screenshot(self):
        # Take a screenshot using PyAutoGUI
        try:
            import pyautogui

            # Create a timestamp for the screenshot filename
            timestamp = (
                datetime.now()
                .strftime(
                    "%Y%m%d_%H%M%S"
                )
            )

            # Create the screenshot filename
            file_name = (
                f"screenshot_"
                f"{timestamp}.png"
            )

            # Create the complete screenshot path
            file_path = (
                self.screenshot_folder
                / file_name
            )

            # Capture the screen
            screenshot = (
                pyautogui.screenshot()
            )

            # Save the screenshot
            screenshot.save(
                file_path
            )

            return (
                f"Screenshot saved to "
                f"{file_path}"
            )

        except ImportError:
            return (
                "PyAutoGUI is not installed. "
                "Run: python -m pip install pyautogui"
            )

        except Exception as e:
            return (
                f"Could not take screenshot: {e}"
            )

    # System automation

    def system_information(self):
        # Get information about the operating system
        try:
            system = (
                platform.system()
            )

            release = (
                platform.release()
            )

            version = (
                platform.version()
            )

            machine = (
                platform.machine()
            )

            processor = (
                platform.processor()
            )

            return (
                f"System: {system}\n"
                f"Release: {release}\n"
                f"Version: {version}\n"
                f"Machine: {machine}\n"
                f"Processor: {processor}"
            )

        except Exception as e:
            return (
                f"Could not get system "
                f"information: {e}"
            )

    def lock_computer(self):
        # Lock the Windows computer
        try:
            os.system(
                "rundll32.exe "
                "user32.dll,LockWorkStation"
            )

            return "Locking computer..."

        except Exception as e:
            return (
                f"Could not lock computer: {e}"
            )

    # Time and date automation

    def get_time(self):
        # Get the current system time
        current_time = (
            datetime.now()
            .strftime(
                "%I:%M:%S %p"
            )
        )

        return (
            f"The current time is "
            f"{current_time}."
        )

    def get_date(self):
        # Get the current system date
        current_date = (
            datetime.now()
            .strftime(
                "%d %B %Y"
            )
        )

        return (
            f"Today's date is "
            f"{current_date}."
        )