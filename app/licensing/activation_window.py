import customtkinter as ctk
from tkinter import messagebox

from app.licensing.device import get_device_id
from app.licensing.api import validate_license
from app.licensing.storage import save_license


class ActivationWindow(ctk.CTk):

    def __init__(self):

        super().__init__()

        self.title("Activate Application")

        self.geometry("400x300")

        ctk.CTkLabel(
            self,
            text="Email"
        ).pack(pady=10)

        self.email_entry = ctk.CTkEntry(self, width=300)

        self.email_entry.pack()

        ctk.CTkLabel(
            self,
            text="Activation Code"
        ).pack(pady=10)

        self.code_entry = ctk.CTkEntry(self, width=300)

        self.code_entry.pack()

        ctk.CTkButton(
            self,
            text="Activate",
            command=self.activate
        ).pack(pady=30)

    def activate(self):

        email = self.email_entry.get()

        code = self.code_entry.get()

        device_id = get_device_id()

        result = validate_license(
            email,
            code,
            device_id
        )

        if result.get("success"):

            save_license({
                "email": email,
                "activation_code": code,
                "device_id": device_id,
                "activated": True
            })

            messagebox.showinfo(
                "Success",
                "Activation Successful"
            )

            self.destroy()

        else:

            messagebox.showerror(
                "Failed",
                result.get("message")
            )