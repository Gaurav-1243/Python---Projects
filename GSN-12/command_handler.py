import os
import subprocess
import webbrowser
import platform

from urllib.parse import quote
from pathlib import Path
from datetime import datetime

from automation import Automation
from producitivity import ProductivityTools


class AutomationCommandHandler:

    def __init__(self):

        # Create automation object
        self.automation = Automation()

        # Create productivity object
        self.productivity = ProductivityTools()

        # Main data directory
        self.data_folder = Path(
            "data"
        )

        self.data_folder.mkdir(
            exist_ok=True
        )

    def handle(self, command):

        # Remove unnecessary spaces
        command = command.strip()

        # Check for empty command
        if command == "":
            return "Please enter a command."

        # Keep original command
        # This preserves capital letters in notes,
        # file names, clipboard text, etc.
        original_command = command

        # Lowercase command for matching
        command = command.lower()

        # =================================================
        # APPLICATION COMMANDS
        # =================================================

        if command == "open vscode":

            return self.open_vscode()

        elif command == "open vs code":

            return self.open_vscode()

        elif command == "open visual studio code":

            return self.open_vscode()

        elif command == "open notepad":

            return self.open_notepad()

        elif command == "open calculator":

            return self.open_calculator()

        elif command == "open explorer":

            return self.open_explorer()

        elif command == "open file explorer":

            return self.open_explorer()

        elif command == "open jupyter":

            return self.open_jupyter()

        elif command == "open jupyter notebook":

            return self.open_jupyter()

        # =================================================
        # BROWSER COMMANDS
        # =================================================

        elif command == "open google":

            return self.open_google()

        elif command == "open chrome":

            return self.open_chrome()

        elif command == "open chatgpt":

            return self.open_chatgpt()

        elif command == "open whatsapp":

            return self.open_whatsapp()

        elif command.startswith("search "):

            query = original_command[
                len("search "):
            ].strip()

            return self.google_search(
                query
            )

        elif command.startswith("google "):

            query = original_command[
                len("google "):
            ].strip()

            return self.google_search(
                query
            )

        # =================================================
        # PRODUCTIVITY COMMANDS
        # =================================================

        elif command == "take screenshot":

            return self.productivity.take_screenshot()

        elif command == "screenshot":

            return self.productivity.take_screenshot()

        elif command.startswith("save note "):

            note = original_command[
                len("save note "):
            ].strip()

            return self.productivity.create_note(
                note
            )

        elif command.startswith("note "):

            note = original_command[
                len("note "):
            ].strip()

            return self.productivity.create_note(
                note
            )

        elif command == "read notes":

            return self.productivity.read_notes()

        elif command == "show notes":

            return self.productivity.read_notes()

        elif command.startswith("copy "):

            text = original_command[
                len("copy "):
            ].strip()

            return self.productivity.set_clipboard(
                text
            )

        elif command == "read clipboard":

            return self.productivity.get_clipboard()

        elif command == "get clipboard":

            return self.productivity.get_clipboard()

        # =================================================
        # FILE AND FOLDER COMMANDS
        # =================================================

        elif command.startswith(
            "create folder "
        ):

            folder_name = original_command[
                len("create folder "):
            ].strip()

            return self.productivity.create_folder(
                folder_name
            )

        elif command.startswith(
            "create file "
        ):

            file_name = original_command[
                len("create file "):
            ].strip()

            return self.productivity.create_file(
                file_name
            )

        elif command.startswith(
            "open path "
        ):

            path = original_command[
                len("open path "):
            ].strip()

            return self.productivity.open_path(
                path
            )

        elif command == "open downloads":

            return self.open_downloads()

        elif command == "open desktop":

            return self.open_desktop()

        elif command == "open documents":

            return self.open_documents()

        # =================================================
        # SYSTEM COMMANDS
        # =================================================

        elif command == "system info":

            return self.system_information()

        elif command == "system information":

            return self.system_information()

        elif command == "lock computer":

            return self.lock_computer()

        # =================================================
        # BASIC ASSISTANT COMMANDS
        # =================================================

        elif command == "hello":

            return (
                "Hello! I am GSN12. "
                "How can I help you?"
            )

        elif command == "hi":

            return (
                "Hello! I am GSN12. "
                "How can I help you?"
            )

        elif command == "hey":

            return (
                "Hey! What can I do for you?"
            )

        elif command == "who are you":

            return (
                "I am GSN12, your "
                "Python desktop assistant."
            )

        elif command == "what can you do":

            return self.available_commands()

        elif command == "help":

            return self.available_commands()

        elif command == "time":

            return self.get_time()

        elif command == "date":

            return self.get_date()

        # =================================================
        # UNKNOWN COMMAND
        # =================================================

        else:

            return (
                "Sorry, I don't understand "
                "that command yet.\n"
                "Type 'help' to see "
                "available commands."
            )

    # =====================================================
    # APPLICATION COMMANDS
    # =====================================================

    def open_vscode(self):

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

        try:

            subprocess.Popen(
                ["calc.exe"]
            )

            return "Opening Calculator..."

        except Exception as e:

            return (
                f"Could not open Calculator: {e}"
            )

    def open_explorer(self):

        try:

            os.startfile(
                os.path.expanduser("~")
            )

            return "Opening File Explorer..."

        except Exception as e:

            return (
                f"Could not open "
                f"File Explorer: {e}"
            )

    def open_jupyter(self):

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
                f"Could not open "
                f"Jupyter Notebook: {e}"
            )

    # =====================================================
    # BROWSER COMMANDS
    # =====================================================

    def open_google(self):

        try:

            webbrowser.open(
                "https://www.google.com"
            )

            return "Opening Google..."

        except Exception as e:

            return (
                f"Could not open Google: {e}"
            )

    def open_chrome(self):

        try:

            chrome_paths = [

                os.path.expandvars(
                    r"%ProgramFiles%\Google\Chrome\Application\chrome.exe"
                ),

                os.path.expandvars(
                    r"%ProgramFiles(x86)%\Google\Chrome\Application\chrome.exe"
                ),

                os.path.expandvars(
                    r"%LocalAppData%\Google\Chrome\Application\chrome.exe"
                )
            ]

            for path in chrome_paths:

                if os.path.exists(path):

                    subprocess.Popen(
                        [path]
                    )

                    return (
                        "Opening Google Chrome..."
                    )

            webbrowser.open(
                "https://www.google.com"
            )

            return (
                "Chrome was not found. "
                "Opening your default browser."
            )

        except Exception as e:

            return (
                f"Could not open Chrome: {e}"
            )

    def open_chatgpt(self):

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

        try:

            webbrowser.open(
                "https://web.whatsapp.com"
            )

            return (
                "Opening WhatsApp Web..."
            )

        except Exception as e:

            return (
                f"Could not open WhatsApp Web: {e}"
            )

    def google_search(self, query):

        if not query:

            return (
                "Please provide something "
                "to search."
            )

        try:

            encoded_query = quote(
                query
            )

            search_url = (
                "https://www.google.com/search?q="
                + encoded_query
            )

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

    # =====================================================
    # FILE AND FOLDER COMMANDS
    # =====================================================

    def open_downloads(self):

        try:

            downloads = (
                Path.home()
                / "Downloads"
            )

            return self.productivity.open_path(
                str(downloads)
            )

        except Exception as e:

            return (
                f"Could not open Downloads: {e}"
            )

    def open_desktop(self):

        try:

            desktop = (
                Path.home()
                / "Desktop"
            )

            return self.productivity.open_path(
                str(desktop)
            )

        except Exception as e:

            return (
                f"Could not open Desktop: {e}"
            )

    def open_documents(self):

        try:

            documents = (
                Path.home()
                / "Documents"
            )

            return self.productivity.open_path(
                str(documents)
            )

        except Exception as e:

            return (
                f"Could not open Documents: {e}"
            )

    # =====================================================
    # SYSTEM COMMANDS
    # =====================================================

    def system_information(self):

        try:

            system = platform.system()

            release = platform.release()

            version = platform.version()

            machine = platform.machine()

            processor = platform.processor()

            return (
                f"System: {system}\n"
                f"Release: {release}\n"
                f"Version: {version}\n"
                f"Machine: {machine}\n"
                f"Processor: {processor}"
            )

        except Exception as e:

            return (
                f"Could not get "
                f"system information: {e}"
            )

    def lock_computer(self):

        try:

            os.system(
                "rundll32.exe "
                "user32.dll,LockWorkStation"
            )

            return "Locking computer..."

        except Exception as e:

            return (
                f"Could not lock "
                f"computer: {e}"
            )

    # =====================================================
    # BASIC ASSISTANT COMMANDS
    # =====================================================

    def get_time(self):

        current_time = datetime.now().strftime(
            "%I:%M:%S %p"
        )

        return (
            f"The current time is "
            f"{current_time}."
        )

    def get_date(self):

        current_date = datetime.now().strftime(
            "%d %B %Y"
        )

        return (
            f"Today's date is "
            f"{current_date}."
        )

    # =====================================================
    # AVAILABLE COMMANDS
    # =====================================================

    def available_commands(self):

        return (
            "Available commands:\n\n"

            "Applications:\n"
            "• open vscode\n"
            "• open notepad\n"
            "• open calculator\n"
            "• open explorer\n"
            "• open jupyter\n\n"

            "Browser:\n"
            "• open google\n"
            "• open chrome\n"
            "• open chatgpt\n"
            "• open whatsapp\n"
            "• search <query>\n"
            "• google <query>\n\n"

            "Productivity:\n"
            "• take screenshot\n"
            "• save note <text>\n"
            "• read notes\n"
            "• copy <text>\n"
            "• read clipboard\n\n"

            "Files:\n"
            "• create folder <name>\n"
            "• create file <name>\n"
            "• open path <path>\n"
            "• open downloads\n"
            "• open desktop\n"
            "• open documents\n\n"

            "System:\n"
            "• system info\n"
            "• lock computer\n\n"

            "Assistant:\n"
            "• hello\n"
            "• who are you\n"
            "• what can you do\n"
            "• time\n"
            "• date\n"
            "• help"
        )