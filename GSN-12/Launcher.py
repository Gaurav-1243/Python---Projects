import customtkinter as ctk

from gui import GSN12GUI
from voice import VoiceAssistant


class launcher:

    def __init__(self):

        # Create floating GSN12 icon window
        self.window = ctk.CTk()

        self.window.geometry(
            "70x30+100+100"
        )

        # Remove normal title bar
        self.window.overrideredirect(
            True
        )

        # Keep icon above other windows
        self.window.attributes(
            "-topmost",
            True
        )

        # Make black background transparent
        self.window.wm_attributes(
            "-transparentcolor",
            "black"
        )

        self.window.configure(
            fg_color="black"
        )

        # Mouse drag values
        self.offset_x = 0
        self.offset_y = 0
        self.dragging = False

        # Assistant GUI reference
        self.assistant = None

        # Create voice assistant
        self.voice = VoiceAssistant(
            self.voice_command_received
        )

        # Start voice recognition
        self.voice.start()

        # Create floating GSN12 button
        self.label = ctk.CTkLabel(
            self.window,
            text="GSN12",
            width=70,
            height=30,
            corner_radius=15,
            fg_color="#186C8E",
            text_color="white",
            font=("Arial", 12, "bold")
        )

        self.label.pack(
            fill="both",
            expand=True
        )

        # Left mouse button
        self.label.bind(
            "<Button-1>",
            self.start_move
        )

        self.label.bind(
            "<B1-Motion>",
            self.move_window
        )

        self.label.bind(
            "<ButtonRelease-1>",
            self.on_release
        )

        # Right mouse button
        self.label.bind(
            "<Button-3>",
            self.show_context_menu
        )

        self.label.configure(
            cursor="hand2"
        )

        # Create right-click menu
        self.context_menu = ctk.CTkMenu(
            self.window
        )

        self.context_menu.add_command(
            label="Open GSN12",
            command=self.launch_assistant
        )

        self.context_menu.add_command(
            label="Hide GSN12",
            command=self.hide_assistant
        )

        self.context_menu.add_separator()

        self.context_menu.add_command(
            label="Exit GSN12",
            command=self.close_application
        )

        # Handle launcher closing
        self.window.protocol(
            "WM_DELETE_WINDOW",
            self.close_application
        )

    # -------------------------------------------------
    # RIGHT-CLICK MENU
    # -------------------------------------------------

    def show_context_menu(self, event):

        try:

            self.context_menu.tk_popup(
                event.x_root,
                event.y_root
            )

        finally:

            self.context_menu.grab_release()

    def hide_assistant(self):

        if self.assistant is not None:

            self.assistant.hide()

    # -------------------------------------------------
    # VOICE
    # -------------------------------------------------

    def voice_command_received(self, command):

        print(
            "Voice Command:",
            command
        )

        # Move processing to Tkinter main thread
        self.window.after(
            0,
            lambda: self.handle_voice_command(
                command
            )
        )

    def handle_voice_command(self, command):

        # Open GUI automatically if closed
        if self.assistant is None:

            self.launch_assistant()

        # Send command to GUI
        self.assistant.process_voice_command(
            command
        )

    # -------------------------------------------------
    # DRAGGING
    # -------------------------------------------------

    def start_move(self, event):

        self.offset_x = event.x
        self.offset_y = event.y

        self.dragging = False

    def move_window(self, event):

        self.dragging = True

        x = (
            self.window.winfo_x()
            + event.x
            - self.offset_x
        )

        y = (
            self.window.winfo_y()
            + event.y
            - self.offset_y
        )

        self.window.geometry(
            f"+{x}+{y}"
        )

    def on_release(self, event):

        # Open GUI only when it was a click,
        # not a drag
        if not self.dragging:

            self.launch_assistant()

        self.dragging = False

    # -------------------------------------------------
    # ASSISTANT GUI
    # -------------------------------------------------

    def launch_assistant(self):

        # If GUI already exists,
        # bring it to the front
        if self.assistant is not None:

            self.assistant.window.deiconify()

            self.assistant.window.lift()

            self.assistant.window.focus_force()

            return

        # Create GUI
        self.assistant = GSN12GUI(
            self.voice
        )

        # Show GUI
        self.assistant.show()

        # Handle GUI close button
        self.assistant.window.protocol(
            "WM_DELETE_WINDOW",
            self.on_assistant_close
        )

    def on_assistant_close(self):

        if self.assistant is None:

            return

        # Destroy GUI only
        self.assistant.window.destroy()

        self.assistant = None

        print(
            "GSN12 Assistant window closed."
        )

    # COMPLETE APPLICATION EXIT

    def close_application(self):

        print(
            "Closing GSN12..."
        )

        # Stop voice recognition
        if self.voice:

            self.voice.stop()

        # Destroy assistant GUI
        if self.assistant is not None:

            try:

                self.assistant.window.destroy()

            except Exception:

                pass

            self.assistant = None

        # Destroy floating icon
        try:

            self.window.destroy()

        except Exception:

            pass

        print(
            "GSN12 application closed."
        )

    # RUN

    def run(self):

        self.window.mainloop()


if __name__ == "__main__":

    app = launcher()

    app.run()