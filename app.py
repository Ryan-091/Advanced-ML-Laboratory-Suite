import tkinter as tk
from tkinter import messagebox
import importlib
import sys
import threading


class AMLLabSuite:

    def __init__(self, root):
        self.root = root
        self.root.title("Advanced Machine Learning Laboratory Suite")
        self.root.geometry("900x650")
        self.root.configure(bg="#1e1e1e")

        self.experiments = [
            ("Exp 1: Find-S Algorithm", "finds"),
            ("Exp 2: Candidate Elimination", "candidate"),
            ("Exp 3: ID3 Decision Tree", "id3"),
            ("Exp 4: Artificial Neural Network", "ann"),
            ("Exp 5: Naive Bayes Classification", "naive_bayes"),
            ("Exp 6: Document Classification", "document_classifier"),
            ("Exp 7: Bayesian Network", "bayesian_network"),
            ("Exp 8: EM & K-Means Clustering", "em_kmeans"),
            ("Exp 9: K-Nearest Neighbors", "knn"),
            ("Exp 10: Locally Weighted Regression", "lwr")
        ]

        self.setup_ui()

    def setup_ui(self):

        header = tk.Label(
            self.root,
            text="AML Laboratory Suite Dashboard",
            font=("Segoe UI", 18, "bold"),
            bg="#2d2d2d",
            fg="#ffffff",
            pady=15
        )
        header.pack(fill=tk.X)

        main_frame = tk.Frame(
            self.root,
            bg="#1e1e1e"
        )
        main_frame.pack(
            fill=tk.BOTH,
            expand=True,
            padx=15,
            pady=15
        )

        # LEFT PANEL
        menu_frame = tk.LabelFrame(
            main_frame,
            text=" Select Experiment ",
            font=("Segoe UI", 10, "bold"),
            bg="#1e1e1e",
            fg="#00adb5",
            padx=10,
            pady=10
        )
        menu_frame.pack(
            side=tk.LEFT,
            fill=tk.Y,
            padx=(0, 10)
        )

        # Buttons
        for title, module_name in self.experiments:

            btn = tk.Button(
                menu_frame,
                text=title,
                font=("Segoe UI", 9),
                bg="#333333",
                fg="#ffffff",
                activebackground="#00adb5",
                activeforeground="#ffffff",
                relief=tk.FLAT,
                anchor="w",
                padx=10,
                command=lambda m=module_name, t=title:
                self.execute_experiment(m, t)
            )

            btn.pack(
                fill=tk.X,
                pady=3
            )

            btn.bind(
                "<Enter>",
                lambda e, b=btn: b.config(bg="#444444")
            )

            btn.bind(
                "<Leave>",
                lambda e, b=btn: b.config(bg="#333333")
            )

        # Clear Console Button
        clear_btn = tk.Button(
            menu_frame,
            text="Clear Console",
            bg="#aa3333",
            fg="white",
            relief=tk.FLAT,
            command=self.clear_console
        )

        clear_btn.pack(
            fill=tk.X,
            pady=10
        )

        # RIGHT PANEL
        output_frame = tk.LabelFrame(
            main_frame,
            text=" Execution Console Output ",
            font=("Segoe UI", 10, "bold"),
            bg="#1e1e1e",
            fg="#00adb5",
            padx=10,
            pady=10
        )

        output_frame.pack(
            side=tk.RIGHT,
            fill=tk.BOTH,
            expand=True
        )

        scrollbar = tk.Scrollbar(output_frame)
        scrollbar.pack(
            side=tk.RIGHT,
            fill=tk.Y
        )

        self.console = tk.Text(
            output_frame,
            wrap=tk.WORD,
            yscrollcommand=scrollbar.set,
            bg="#2d2d2d",
            fg="#a9b7c6",
            insertbackground="white",
            font=("Consolas", 10)
        )

        self.console.pack(
            fill=tk.BOTH,
            expand=True
        )

        scrollbar.config(
            command=self.console.yview
        )

        self.log_message(
            "System initialized. Click any experiment on the left menu pane to execute and review metrics."
        )

    def clear_console(self):

        self.console.config(state=tk.NORMAL)
        self.console.delete("1.0", tk.END)
        self.console.config(state=tk.DISABLED)

    def log_message(self, text):

        self.console.config(state=tk.NORMAL)

        self.console.insert(
            tk.END,
            text + "\n" + "-" * 60 + "\n"
        )

        self.console.see(tk.END)

        self.console.config(state=tk.DISABLED)

    def execute_experiment(self, module_name, display_title):

        self.log_message(
            f"Executing: {display_title}..."
        )

        def worker():

            try:

                full_module_path = (
                    f"algorithms.{module_name}"
                )

                if full_module_path in sys.modules:

                    module = importlib.reload(
                        sys.modules[full_module_path]
                    )

                else:

                    module = importlib.import_module(
                        full_module_path
                    )

                if hasattr(module, "run"):

                    result = module.run()

                    self.root.after(
                        0,
                        lambda: self.log_message(
                            f"[SUCCESS]\n{result}"
                            if result
                            else "[SUCCESS] Module executed successfully."
                        )
                    )

                else:

                    self.root.after(
                        0,
                        lambda: self.log_message(
                            f"[ERROR] Missing run() in {module_name}.py"
                        )
                    )

            except Exception as e:

                self.root.after(
                    0,
                    lambda: self.log_message(
                        f"[CRITICAL EXECUTION CRASH]\n"
                        f"Exception Type: {type(e).__name__}\n"
                        f"Message: {str(e)}"
                    )
                )

                self.root.after(
                    0,
                    lambda: messagebox.showerror(
                        "Execution Error",
                        f"Failed to run module: {module_name}"
                    )
                )

        threading.Thread(
            target=worker,
            daemon=True
        ).start()


if __name__ == "__main__":

    root = tk.Tk()

    app = AMLLabSuite(root)

    root.mainloop()