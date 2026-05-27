import tkinter as tk
from tkinter import ttk
from main import run_compiler

class CompilerGUI:

    def __init__(self, root):
        self.root = root
        self.root.title("Code Optimization Engine")
        self.root.geometry("1000x620")
        self.root.configure(bg="#1e1e1e")

        self.setup_styles()

        # ---------------- MAIN FRAME ----------------
        main = ttk.Frame(root)
        main.pack(fill="both", expand=True, padx=12, pady=12)

        # Title
        ttk.Label(
            main,
            text="⚡ Intermediate Code Optimization Engine",
            style="Title.TLabel"
        ).pack(pady=(5, 10))

        # ---------------- INPUT ----------------
        input_frame = ttk.LabelFrame(main, text=" Source Code ")
        input_frame.pack(fill="x", pady=5)

        self.input_text = tk.Text(
            input_frame,
            height=8,
            bg="#252526",
            fg="#ffffff",
            insertbackground="white",
            font=("Consolas", 11),
            relief="flat"
        )
        self.input_text.pack(fill="both", expand=True, padx=8, pady=8)

        # ---------------- BUTTONS ----------------
        btn_frame = ttk.Frame(main)
        btn_frame.pack(pady=10)

        self.run_btn = ttk.Button(
            btn_frame,
            text="▶ Run",
            style="Run.TButton",
            command=self.run
        )
        self.run_btn.grid(row=0, column=0, padx=10)

        self.clear_btn = ttk.Button(
            btn_frame,
            text="✖ Clear",
            style="Clear.TButton",
            command=self.clear
        )
        self.clear_btn.grid(row=0, column=1, padx=10)

        self.add_hover_effect(self.run_btn, "#007acc", "#005f99")
        self.add_hover_effect(self.clear_btn, "#444", "#2d2f31")

        # ---------------- OUTPUT ----------------
        output_frame = ttk.Frame(main)
        output_frame.pack(fill="both", expand=True)

        # TAC Output
        tac_frame = ttk.LabelFrame(output_frame, text=" Original TAC ")
        tac_frame.pack(side="left", fill="both", expand=True, padx=5)

        self.tac_output = tk.Text(
            tac_frame,
            bg="#1e1e1e",
            fg="#9cdcfe",
            font=("Consolas", 11),
            relief="flat"
        )
        self.tac_output.pack(fill="both", expand=True, padx=5, pady=5)

        # Optimized Output
        opt_frame = ttk.LabelFrame(output_frame, text=" Optimized TAC ")
        opt_frame.pack(side="right", fill="both", expand=True, padx=5)

        self.opt_output = tk.Text(
            opt_frame,
            bg="#1e1e1e",
            fg="#4ec9b0",
            font=("Consolas", 11),
            relief="flat"
        )
        self.opt_output.pack(fill="both", expand=True, padx=5, pady=5)

        # ---------------- STATUS BAR ----------------
        self.status = tk.StringVar()
        self.status.set("Ready")

        status_bar = ttk.Label(
            root,
            textvariable=self.status,
            anchor="w",
            style="Status.TLabel"
        )
        status_bar.pack(fill="x", side="bottom")

    # ---------------- STYLES ----------------
    def setup_styles(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure("TFrame", background="#1e1e1e")

        style.configure(
            "Title.TLabel",
            background="#1e1e1e",
            foreground="#ffffff",
            font=("Segoe UI", 18, "bold")
        )

        style.configure(
            "TLabelFrame",
            background="#1e1e1e",
            foreground="#ffffff",
            font=("Segoe UI", 10, "bold")
        )

        style.configure(
            "Run.TButton",
            background="#007acc",
            foreground="white",
            padding=8,
            font=("Segoe UI", 10, "bold"),
            borderwidth=0
        )

        style.configure(
            "Clear.TButton",
            background="#444",
            foreground="white",
            padding=8,
            font=("Segoe UI", 10),
            borderwidth=0
        )

        style.configure(
            "Status.TLabel",
            background="#2d2d2d",
            foreground="#cccccc",
            padding=5,
            font=("Segoe UI", 9)
        )

    # ---------------- BUTTON EFFECT ----------------
    def add_hover_effect(self, button, normal, hover):
        def on_enter(e):
            button.config(cursor="hand2")
            button.configure(style="")
            button.configure(background=hover)

        def on_leave(e):
            button.configure(background=normal)

        button.bind("<Enter>", on_enter)
        button.bind("<Leave>", on_leave)

    # ---------------- MAIN LOGIC ----------------
    def run(self):
        code = self.input_text.get("1.0", tk.END).strip()

        self.tac_output.delete("1.0", tk.END)
        self.opt_output.delete("1.0", tk.END)

        if not code:
            self.status.set("⚠ Please enter code")
            return

        try:
            self.status.set("Running compiler...")

            tac, optimized = run_compiler(code)

            # Display TAC
            for line in tac:
                self.tac_output.insert(tk.END, line + "\n")

            # Display Optimized
            for line in optimized:
                self.opt_output.insert(tk.END, line + "\n")

            self.status.set("✅ Optimization completed successfully")

        except Exception as e:
            self.status.set("❌ Error occurred")
            self.opt_output.insert(tk.END, f"Error: {e}")

    def clear(self):
        self.input_text.delete("1.0", tk.END)
        self.tac_output.delete("1.0", tk.END)
        self.opt_output.delete("1.0", tk.END)
        self.status.set("Cleared")

# ---------------- RUN ----------------
if __name__ == "__main__":
    root = tk.Tk()
    app = CompilerGUI(root)
    root.mainloop()