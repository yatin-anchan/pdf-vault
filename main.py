import os
import customtkinter as ctk
from tkinter import filedialog, messagebox
from app.core.encryptor import encrypt_pdfs
from app.core.decryptor import decrypt_pdfs
import threading
from app.licensing.validator import validate_saved_license
from app.licensing.activation_window import ActivationWindow

# ─────────────────────────────────────────
# LICENSE VALIDATION
# ─────────────────────────────────────────

result = validate_saved_license()

if not result["success"]:
    activation = ActivationWindow()
    activation.mainloop()
    result = validate_saved_license()
    if not result["success"]:
        messagebox.showerror(
            "License Error",
            result["message"]
        )
        raise SystemExit
# ─────────────────────────────────────────
#  APP BOOTSTRAP
# ─────────────────────────────────────────
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("PDF Vault")
import os

icon_path = os.path.join(
    os.path.dirname(__file__),
    "assets",
    "icon.ico"
)

app.iconbitmap(icon_path)
app.minsize(1100, 700)
app.resizable(True, True)
try:
    app.state("zoomed")
except Exception:
    app.attributes("-zoomed", True)

# ─────────────────────────────────────────
#  STATE
# ─────────────────────────────────────────
encrypt_files      = []
decrypt_files      = []
encrypt_output_dir = ""
decrypt_output_dir = ""
is_dark            = True

# ─────────────────────────────────────────
#  PALETTE
# ─────────────────────────────────────────
SIDEBAR_BG  = ("#e4e4ef", "#111118")
MAIN_BG     = ("#f0f0f8", "#18181f")
CARD_BG     = ("#ffffff", "#20202c")
CARD_BORDER = ("#d0d0df", "#2c2c3c")
ACCENT      = "#635bff"
ACCENT_H    = "#7068ff"
GREEN       = "#16a34a"
GREEN_H     = "#15803d"
MUTED       = ("gray45", "gray55")
INPUT_BG    = ("#f5f5fc", "#14141c")

# ─────────────────────────────────────────
#  ROOT LAYOUT  — sidebar | main
# ─────────────────────────────────────────
app.grid_columnconfigure(0, weight=0, minsize=230)
app.grid_columnconfigure(1, weight=1)
app.grid_rowconfigure(0, weight=1)

# ══════════════════════════════════════════
#  SIDEBAR
# ══════════════════════════════════════════
sidebar = ctk.CTkFrame(app, fg_color=SIDEBAR_BG, corner_radius=0, width=230)
sidebar.grid(row=0, column=0, sticky="nsew")
sidebar.grid_propagate(False)
sidebar.grid_columnconfigure(0, weight=1)
sidebar.grid_rowconfigure(5, weight=1)   # spacer before footer

# Logo
logo_box = ctk.CTkFrame(sidebar, fg_color="transparent")
logo_box.grid(row=0, column=0, padx=24, pady=(36, 4), sticky="w")

ctk.CTkLabel(logo_box, text="PDF Vault",
             font=ctk.CTkFont(size=22, weight="bold")).pack(anchor="w")
ctk.CTkLabel(logo_box, text="Encryption Utility",
             font=ctk.CTkFont(size=11), text_color=MUTED).pack(anchor="w")

ctk.CTkFrame(sidebar, height=1, fg_color=CARD_BORDER).grid(
    row=1, column=0, padx=18, pady=(18, 16), sticky="ew")

ctk.CTkLabel(sidebar, text="OPERATIONS",
             font=ctk.CTkFont(size=10, weight="bold"),
             text_color=MUTED).grid(row=2, column=0, padx=24, pady=(0, 6), sticky="w")

# Nav buttons
def _nav(row, icon, label, cmd):
    b = ctk.CTkButton(
        sidebar, text=f"  {icon}   {label}", anchor="w",
        height=44, corner_radius=10,
        font=ctk.CTkFont(size=13, weight="bold"),
        fg_color="transparent",
        hover_color=("#d8d8ec", "#26263a"),
        text_color=("gray20", "gray85"),
        border_width=0, command=cmd)
    b.grid(row=row, column=0, padx=10, pady=2, sticky="ew")
    return b

def show_encrypt():
    encrypt_frame.tkraise()
    btn_enc.configure(fg_color=(ACCENT, ACCENT), text_color=("white", "white"),
                      hover_color=(ACCENT_H, ACCENT_H))
    btn_dec.configure(fg_color="transparent", text_color=("gray20", "gray85"),
                      hover_color=("#d8d8ec", "#26263a"))
    page_title.configure(text="Encrypt PDFs")
    page_sub.configure(text="Lock your PDFs with a password — files are saved with an 'encrypted_' prefix.")

def show_decrypt():
    decrypt_frame.tkraise()
    btn_dec.configure(fg_color=(GREEN, GREEN), text_color=("white", "white"),
                      hover_color=(GREEN_H, GREEN_H))
    btn_enc.configure(fg_color="transparent", text_color=("gray20", "gray85"),
                      hover_color=("#d8d8ec", "#26263a"))
    page_title.configure(text="Decrypt PDFs")
    page_sub.configure(text="Unlock password-protected PDFs — files are saved with a 'decrypted_' prefix.")

btn_enc = _nav(3, "🔐", "Encrypt PDFs", show_encrypt)
btn_dec = _nav(4, "🔓", "Decrypt PDFs", show_decrypt)

# Spacer (row 5 has weight=1)

# Theme toggle
def toggle_theme():
    global is_dark
    is_dark = not is_dark
    ctk.set_appearance_mode("dark" if is_dark else "light")
    theme_btn.configure(text="  ☀   Light Mode" if is_dark else "  🌙   Dark Mode")

theme_btn = ctk.CTkButton(
    sidebar, text="  ☀   Light Mode", anchor="w",
    height=40, corner_radius=10,
    font=ctk.CTkFont(size=12),
    fg_color="transparent",
    hover_color=("#d8d8ec", "#26263a"),
    text_color=MUTED,
    border_width=1, border_color=CARD_BORDER,
    command=toggle_theme)
theme_btn.grid(row=6, column=0, padx=12, pady=(0, 28), sticky="ew")

# ══════════════════════════════════════════
#  MAIN AREA
# ══════════════════════════════════════════
main = ctk.CTkFrame(app, fg_color=MAIN_BG, corner_radius=0)
main.grid(row=0, column=1, sticky="nsew")
main.grid_columnconfigure(0, weight=1)
main.grid_rowconfigure(2, weight=1)

# Top bar
topbar = ctk.CTkFrame(main, fg_color="transparent")
topbar.grid(row=0, column=0, sticky="ew", padx=40, pady=(32, 0))

page_title = ctk.CTkLabel(topbar, text="Encrypt PDFs",
                          font=ctk.CTkFont(size=26, weight="bold"))
page_title.pack(anchor="w")

page_sub = ctk.CTkLabel(
    topbar,
    text="Lock your PDFs with a password — files are saved with an 'encrypted_' prefix.",
    font=ctk.CTkFont(size=13), text_color=MUTED)
page_sub.pack(anchor="w", pady=(4, 0))

# Divider
ctk.CTkFrame(main, height=1, fg_color=CARD_BORDER).grid(
    row=1, column=0, padx=40, pady=(20, 0), sticky="ew")

# Stack container
stack = ctk.CTkFrame(main, fg_color="transparent")
stack.grid(row=2, column=0, sticky="nsew", padx=40, pady=28)
stack.grid_columnconfigure(0, weight=1)
stack.grid_rowconfigure(0, weight=1)

# ─── card helper ───
def make_card(parent, title, subtitle=None):
    """Returns (card_frame, body_frame)."""
    c = ctk.CTkFrame(parent, fg_color=CARD_BG, corner_radius=14,
                     border_width=1, border_color=CARD_BORDER)
    ctk.CTkLabel(c, text=title,
                 font=ctk.CTkFont(size=14, weight="bold")).pack(
        anchor="w", padx=22, pady=(18, 0))
    if subtitle:
        ctk.CTkLabel(c, text=subtitle,
                     font=ctk.CTkFont(size=11), text_color=MUTED).pack(
            anchor="w", padx=22, pady=(2, 0))
    body = ctk.CTkFrame(c, fg_color="transparent")
    body.pack(fill="both", expand=True, padx=22, pady=(10, 20))
    return c, body

# ══════════════════════════════════════════
#  ENCRYPT PANEL
# ══════════════════════════════════════════
encrypt_frame = ctk.CTkFrame(stack, fg_color="transparent")
encrypt_frame.grid(row=0, column=0, sticky="nsew")
encrypt_frame.grid_columnconfigure(0, weight=1)
encrypt_frame.grid_rowconfigure(0, weight=1)   # file card stretches

# — File list card (stretches vertically) —
fc_e, fb_e = make_card(encrypt_frame,
                       "Step 1  ·  Select PDF Files",
                       "Choose one or more PDFs to encrypt")
fc_e.grid(row=0, column=0, sticky="nsew", pady=(0, 14))
fc_e.grid_rowconfigure(0, weight=1)
fb_e.grid_columnconfigure(0, weight=1)

toolbar_e = ctk.CTkFrame(fb_e, fg_color="transparent")
toolbar_e.pack(fill="x", pady=(0, 10))

enc_add_btn = ctk.CTkButton(
    toolbar_e, text="＋  Add PDF Files",
    width=150, height=38, corner_radius=8,
    font=ctk.CTkFont(size=13, weight="bold"),
    fg_color=ACCENT, hover_color=ACCENT_H,
    command=lambda: _select("encrypt"))
enc_add_btn.pack(side="left")

enc_count_lbl = ctk.CTkLabel(toolbar_e, text="No files selected",
                             font=ctk.CTkFont(size=12), text_color=MUTED)
enc_count_lbl.pack(side="left", padx=16)

ctk.CTkButton(
    toolbar_e, text="Clear", width=70, height=38, corner_radius=8,
    font=ctk.CTkFont(size=12),
    fg_color="transparent", border_width=1, border_color=CARD_BORDER,
    text_color=MUTED, hover_color=("#dcdcec", "#26263a"),
    command=lambda: _clear("encrypt")).pack(side="right")

enc_list = ctk.CTkTextbox(
    fb_e, corner_radius=8,
    border_width=1, border_color=CARD_BORDER,
    fg_color=INPUT_BG,
    font=ctk.CTkFont(family="Courier New", size=12),
    state="disabled")
enc_list.pack(fill="both", expand=True)

# — Bottom 3-column row —
bot_e = ctk.CTkFrame(encrypt_frame, fg_color="transparent")
bot_e.grid(row=1, column=0, sticky="ew", pady=(0, 0))
bot_e.grid_columnconfigure(0, weight=1)
bot_e.grid_columnconfigure(1, weight=1)
bot_e.grid_columnconfigure(2, weight=1)

# Output folder
oc_e, ob_e = make_card(bot_e, "Step 2  ·  Output Folder", "Where to save encrypted files")
oc_e.grid(row=0, column=0, sticky="nsew", padx=(0, 10))

enc_folder_btn = ctk.CTkButton(
    ob_e, text="Browse Folder…",
    height=40, corner_radius=8,
    font=ctk.CTkFont(size=13),
    fg_color=("gray82", "#2a2a3c"),
    hover_color=("gray72", "#36364c"),
    text_color=("gray15", "gray88"),
    command=lambda: _folder("encrypt"))
enc_folder_btn.pack(fill="x", pady=(0, 10))

enc_folder_lbl = ctk.CTkLabel(ob_e, text="No folder selected",
                              font=ctk.CTkFont(size=11), text_color=MUTED,
                              wraplength=280, justify="left")
enc_folder_lbl.pack(anchor="w")

# Password
pc_e, pb_e = make_card(bot_e, "Step 3  ·  Set Password", "Enter and confirm your password")
pc_e.grid(row=0, column=1, sticky="nsew", padx=5)

enc_pw1 = ctk.CTkEntry(pb_e, placeholder_text="Password…", show="●",
                       height=40, corner_radius=8, border_width=1,
                       font=ctk.CTkFont(size=13), fg_color=INPUT_BG)
enc_pw1.pack(fill="x", pady=(0, 8))

enc_pw2 = ctk.CTkEntry(pb_e, placeholder_text="Confirm password…", show="●",
                       height=40, corner_radius=8, border_width=1,
                       font=ctk.CTkFont(size=13), fg_color=INPUT_BG)
enc_pw2.pack(fill="x")

# Action
ac_e, ab_e = make_card(bot_e, "Step 4  ·  Run", "Encrypt all selected files")
ac_e.grid(row=0, column=2, sticky="nsew", padx=(10, 0))

enc_run_btn = ctk.CTkButton(
    ab_e, text="🔐  Encrypt All PDFs",
    height=52, corner_radius=10,
    font=ctk.CTkFont(size=14, weight="bold"),
    fg_color=ACCENT, hover_color=ACCENT_H,
    command=lambda: _run("encrypt"))
enc_run_btn.pack(fill="x", pady=(0, 10))

enc_status = ctk.CTkLabel(ab_e, text="",
                          font=ctk.CTkFont(size=12), text_color=MUTED,
                          wraplength=280, justify="left")
enc_status.pack(anchor="w")

# ══════════════════════════════════════════
#  DECRYPT PANEL
# ══════════════════════════════════════════
decrypt_frame = ctk.CTkFrame(stack, fg_color="transparent")
decrypt_frame.grid(row=0, column=0, sticky="nsew")
decrypt_frame.grid_columnconfigure(0, weight=1)
decrypt_frame.grid_rowconfigure(0, weight=1)

fc_d, fb_d = make_card(decrypt_frame,
                       "Step 1  ·  Select Encrypted PDFs",
                       "Choose the password-protected PDFs to unlock")
fc_d.grid(row=0, column=0, sticky="nsew", pady=(0, 14))
fb_d.grid_columnconfigure(0, weight=1)

toolbar_d = ctk.CTkFrame(fb_d, fg_color="transparent")
toolbar_d.pack(fill="x", pady=(0, 10))

dec_add_btn = ctk.CTkButton(
    toolbar_d, text="＋  Add PDF Files",
    width=150, height=38, corner_radius=8,
    font=ctk.CTkFont(size=13, weight="bold"),
    fg_color=GREEN, hover_color=GREEN_H,
    command=lambda: _select("decrypt"))
dec_add_btn.pack(side="left")

dec_count_lbl = ctk.CTkLabel(toolbar_d, text="No files selected",
                             font=ctk.CTkFont(size=12), text_color=MUTED)
dec_count_lbl.pack(side="left", padx=16)

ctk.CTkButton(
    toolbar_d, text="Clear", width=70, height=38, corner_radius=8,
    font=ctk.CTkFont(size=12),
    fg_color="transparent", border_width=1, border_color=CARD_BORDER,
    text_color=MUTED, hover_color=("#dcdcec", "#26263a"),
    command=lambda: _clear("decrypt")).pack(side="right")

dec_list = ctk.CTkTextbox(
    fb_d, corner_radius=8,
    border_width=1, border_color=CARD_BORDER,
    fg_color=INPUT_BG,
    font=ctk.CTkFont(family="Courier New", size=12),
    state="disabled")
dec_list.pack(fill="both", expand=True)

bot_d = ctk.CTkFrame(decrypt_frame, fg_color="transparent")
bot_d.grid(row=1, column=0, sticky="ew")
bot_d.grid_columnconfigure(0, weight=1)
bot_d.grid_columnconfigure(1, weight=1)
bot_d.grid_columnconfigure(2, weight=1)

oc_d, ob_d = make_card(bot_d, "Step 2  ·  Output Folder", "Where to save decrypted files")
oc_d.grid(row=0, column=0, sticky="nsew", padx=(0, 10))

dec_folder_btn = ctk.CTkButton(
    ob_d, text="Browse Folder…",
    height=40, corner_radius=8,
    font=ctk.CTkFont(size=13),
    fg_color=("gray82", "#2a2a3c"),
    hover_color=("gray72", "#36364c"),
    text_color=("gray15", "gray88"),
    command=lambda: _folder("decrypt"))
dec_folder_btn.pack(fill="x", pady=(0, 10))

dec_folder_lbl = ctk.CTkLabel(ob_d, text="No folder selected",
                              font=ctk.CTkFont(size=11), text_color=MUTED,
                              wraplength=280, justify="left")
dec_folder_lbl.pack(anchor="w")

pc_d, pb_d = make_card(bot_d, "Step 3  ·  Enter Password", "Password used to lock these PDFs")
pc_d.grid(row=0, column=1, sticky="nsew", padx=5)

dec_pw = ctk.CTkEntry(pb_d, placeholder_text="Enter password…", show="●",
                      height=40, corner_radius=8, border_width=1,
                      font=ctk.CTkFont(size=13), fg_color=INPUT_BG)
dec_pw.pack(fill="x")

ac_d, ab_d = make_card(bot_d, "Step 4  ·  Run", "Decrypt all selected files")
ac_d.grid(row=0, column=2, sticky="nsew", padx=(10, 0))

dec_run_btn = ctk.CTkButton(
    ab_d, text="🔓  Decrypt All PDFs",
    height=52, corner_radius=10,
    font=ctk.CTkFont(size=14, weight="bold"),
    fg_color=GREEN, hover_color=GREEN_H,
    command=lambda: _run("decrypt"))
dec_run_btn.pack(fill="x", pady=(0, 10))

dec_status = ctk.CTkLabel(ab_d, text="",
                          font=ctk.CTkFont(size=12), text_color=MUTED,
                          wraplength=280, justify="left")
dec_status.pack(anchor="w")

# ══════════════════════════════════════════
#  SHARED LOGIC
# ══════════════════════════════════════════
def _select(mode):
    files = filedialog.askopenfilenames(
        title="Select PDF Files", filetypes=[("PDF Files", "*.pdf")])
    if not files:
        return
    if mode == "encrypt":
        encrypt_files.clear(); encrypt_files.extend(files)
        enc_list.configure(state="normal"); enc_list.delete("0.0", "end")
        for i, f in enumerate(encrypt_files):
            enc_list.insert("end", f"  {i+1:02d}.  {os.path.basename(f)}\n")
        enc_list.configure(state="disabled")
        enc_count_lbl.configure(text=f"{len(encrypt_files)} file(s) selected")
    else:
        decrypt_files.clear(); decrypt_files.extend(files)
        dec_list.configure(state="normal"); dec_list.delete("0.0", "end")
        for i, f in enumerate(decrypt_files):
            dec_list.insert("end", f"  {i+1:02d}.  {os.path.basename(f)}\n")
        dec_list.configure(state="disabled")
        dec_count_lbl.configure(text=f"{len(decrypt_files)} file(s) selected")


def _clear(mode):
    if mode == "encrypt":
        encrypt_files.clear()
        enc_list.configure(state="normal"); enc_list.delete("0.0", "end")
        enc_list.configure(state="disabled")
        enc_count_lbl.configure(text="No files selected")
    else:
        decrypt_files.clear()
        dec_list.configure(state="normal"); dec_list.delete("0.0", "end")
        dec_list.configure(state="disabled")
        dec_count_lbl.configure(text="No files selected")


def _folder(mode):
    global encrypt_output_dir, decrypt_output_dir
    folder = filedialog.askdirectory(title="Select Output Folder")
    if not folder:
        return
    short = folder if len(folder) < 46 else "…" + folder[-43:]
    if mode == "encrypt":
        encrypt_output_dir = folder
        enc_folder_lbl.configure(text=f"📁  {short}")
    else:
        decrypt_output_dir = folder
        dec_folder_lbl.configure(text=f"📁  {short}")

def _encrypt_worker(files, outdir, password, status):

    try:
        encrypt_pdfs(files, outdir, password)

        status.configure(
            text=f"✅  {len(files)} file(s) encrypted.",
            text_color=("#16a34a", "#22c55e")
        )

        messagebox.showinfo(
            "Done",
            f"{len(files)} PDF(s) encrypted.\n\n📁 {outdir}"
        )

    except Exception as e:

        status.configure(
            text=f"❌  {e}",
            text_color="#ef4444"
        )

        messagebox.showerror("Error", str(e))


def _decrypt_worker(files, outdir, password, status):

    try:
        decrypt_pdfs(files, outdir, password)

        status.configure(
            text=f"✅  {len(files)} file(s) decrypted.",
            text_color=("#16a34a", "#22c55e")
        )

        messagebox.showinfo(
            "Done",
            f"{len(files)} PDF(s) decrypted.\n\n📁 {outdir}"
        )

    except Exception as e:

        status.configure(
            text=f"❌  {e}",
            text_color="#ef4444"
        )

        messagebox.showerror("Error", str(e))

def _run(mode):
    if mode == "encrypt":
        pw      = enc_pw1.get()
        pw2     = enc_pw2.get()
        files   = encrypt_files
        outdir  = encrypt_output_dir
        status  = enc_status

        if not files:
            return messagebox.showerror(
                "No Files",
                "Add PDF files first."
            )

        if not outdir:
            return messagebox.showerror(
                "No Folder",
                "Choose an output folder."
            )

        if not pw:
            return messagebox.showerror(
                "No Password",
                "Enter a password."
            )

        if pw != pw2:
            return messagebox.showerror(
                "Mismatch",
                "Passwords do not match."
            )
        status.configure(
            text="⏳ Encrypting PDFs...",
            text_color=("orange", "orange")
        )
        threading.Thread(
            target=_encrypt_worker,
            args=(files, outdir, pw, status),
            daemon=True
        ).start()
    else:
        pw      = dec_pw.get()
        files   = decrypt_files
        outdir  = decrypt_output_dir
        status  = dec_status

        if not files:
            return messagebox.showerror(
                "No Files",
                "Add PDF files first."
            )

        if not outdir:
            return messagebox.showerror(
                "No Folder",
                "Choose an output folder."
            )

        if not pw:
            return messagebox.showerror(
                "No Password",
                "Enter the PDF password."
            )
        status.configure(
            text="⏳ Decrypting PDFs...",
            text_color=("orange", "orange")
        )
        threading.Thread(
            target=_decrypt_worker,
            args=(files, outdir, pw, status),
            daemon=True
        ).start()

# ─────────────────────────────────────────
#  START ON ENCRYPT VIEW
# ─────────────────────────────────────────
show_encrypt()
app.mainloop()