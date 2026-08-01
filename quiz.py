# quiz.py
# Main GUI Application file for the Quiz App

import tkinter as tk
from tkinter import messagebox
from questions import QUIZ_DATA

class QuizApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Modern Quiz Application")
        self.root.geometry("650x580")
        self.root.config(bg="#0A192F")  # Navy Blue Theme
        self.root.resizable(False, False)

        self.quiz_data = QUIZ_DATA
        self.current_question = 0
        self.score = 0
        self.player_name = ""
        self.user_answers = [None] * len(self.quiz_data)
        self.time_left = 15
        self.timer_running = False

        # Build Welcome Screen
        self.create_welcome_screen()

    # --- 1. WELCOME SCREEN ---
    def create_welcome_screen(self):
        self.clear_window()

        title_label = tk.Label(self.root, text="Welcome to Quiz Master", font=("Segoe UI", 22, "bold"), bg="#0A192F", fg="#FFFFFF")
        title_label.pack(pady=40)

        desc_label = tk.Label(self.root, text=f"Test your knowledge across {len(self.quiz_data)} dynamic questions!", font=("Segoe UI", 12), bg="#0A192F", fg="#8892B0")
        desc_label.pack(pady=10)

        self.name_entry = tk.Entry(self.root, font=("Segoe UI", 14), bg="#172A45", fg="#FFFFFF", insertbackground="white", justify="center")
        self.name_entry.pack(pady=20, ipadx=10, ipady=5)
        self.name_entry.insert(0, "Enter your full name...")
        self.name_entry.bind("<FocusIn>", lambda e: self.name_entry.delete(0, "end") if self.name_entry.get() == "Enter your full name..." else None)

        start_btn = tk.Button(self.root, text="Start Quiz", font=("Segoe UI", 12, "bold"), bg="#172A45", fg="#64FFDA", activebackground="#64FFDA", activeforeground="#0A192F", bd=2, relief="solid", command=self.start_quiz)
        start_btn.pack(pady=20, ipadx=20, ipady=5)

    def start_quiz(self):
        name = self.name_entry.get().strip()
        if not name or name == "Enter your full name...":
            messagebox.showwarning("Warning", "Please enter your name to start!")
            return
        self.player_name = name
        self.create_quiz_screen()

    # --- 2. QUIZ SCREEN ---
    def create_quiz_screen(self):
        self.clear_window()

        # Top Bar (Progress & Timer)
        top_frame = tk.Frame(self.root, bg="#0A192F")
        top_frame.pack(fill="x", padx=30, pady=20)

        self.q_count_label = tk.Label(top_frame, text="", font=("Segoe UI", 12, "bold"), bg="#0A192F", fg="#8892B0")
        self.q_count_label.pack(side="left")

        self.timer_label = tk.Label(top_frame, text="Time Left: 15s", font=("Segoe UI", 12, "bold"), bg="#172A45", fg="#64FFDA", padx=10, pady=5)
        self.timer_label.pack(side="right")

        # Question Text
        self.question_label = tk.Label(self.root, text="", font=("Segoe UI", 16, "bold"), bg="#0A192F", fg="#FFFFFF", wraplength=550, justify="left")
        self.question_label.pack(pady=15, padx=30, anchor="w")

        # Options Buttons
        self.opt_buttons = []
        for i in range(4):
            btn = tk.Button(self.root, text="", font=("Segoe UI", 12), bg="#172A45", fg="#FFFFFF", activebackground="#172A45", activeforeground="#FFFFFF", anchor="w", padx=15, bd=1, relief="solid", command=lambda idx=i: self.select_option(idx))
            btn.pack(fill="x", padx=30, pady=6, ipady=8)
            self.opt_buttons.append(btn)

        # Navigation Frame
        nav_frame = tk.Frame(self.root, bg="#0A192F")
        nav_frame.pack(fill="x", padx=30, pady=25)

        self.prev_btn = tk.Button(nav_frame, text="Previous", font=("Segoe UI", 11, "bold"), bg="#172A45", fg="#FFFFFF", command=self.prev_question)
        self.prev_btn.pack(side="left")

        exit_btn = tk.Button(nav_frame, text="Exit", font=("Segoe UI", 11, "bold"), bg="#dc3545", fg="#FFFFFF", command=self.exit_quiz)
        exit_btn.pack(side="left", padx=15)

        self.next_btn = tk.Button(nav_frame, text="Next", font=("Segoe UI", 11, "bold"), bg="#172A45", fg="#64FFDA", command=self.next_question)
        self.next_btn.pack(side="right")

        self.load_question()

    def load_question(self):
        self.cancel_timer()
        self.time_left = 15
        self.timer_running = True
        self.update_timer()

        q_data = self.quiz_data[self.current_question]
        self.q_count_label.config(text=f"Question: {self.current_question + 1}/{len(self.quiz_data)}")
        self.question_label.config(text=q_data["q"])

        # Show/Hide Previous button
        if self.current_question > 0:
            self.prev_btn.pack(side="left")
        else:
            self.prev_btn.pack_forget()

        # Update Next/Submit button text
        if self.current_question == len(self.quiz_data) - 1:
            self.next_btn.config(text="Submit")
        else:
            self.next_btn.config(text="Next")

        # Set options text and reset/highlight colors
        user_ans = self.user_answers[self.current_question]
        for i, opt in enumerate(q_data["options"]):
            self.opt_buttons[i].config(text=opt, state="normal")
            
            if user_ans is not None:
                if i == q_data["answer"]:
                    self.opt_buttons[i].config(bg="#28a745")  # Green
                elif i == user_ans:
                    self.opt_buttons[i].config(bg="#dc3545")  # Red
                else:
                    self.opt_buttons[i].config(bg="#172A45")
            else:
                self.opt_buttons[i].config(bg="#172A45")

    def update_timer(self):
        if self.timer_running:
            if self.time_left > 0:
                self.timer_label.config(text=f"Time Left: {self.time_left}s")
                self.time_left -= 1
                self.timer_id = self.root.after(1000, self.update_timer)
            else:
                if self.user_answers[self.current_question] is None:
                    self.user_answers[self.current_question] = -1
                self.next_question()

    def cancel_timer(self):
        self.timer_running = False
        if hasattr(self, 'timer_id'):
            self.root.after_cancel(self.timer_id)

    def select_option(self, index):
        self.cancel_timer()
        q_data = self.quiz_data[self.current_question]
        self.user_answers[self.current_question] = index

        for i in range(4):
            if i == q_data["answer"]:
                self.opt_buttons[i].config(bg="#28a745")
            elif i == index:
                self.opt_buttons[i].config(bg="#dc3545")
            self.opt_buttons[i].config(state="disabled")

    def next_question(self):
        self.cancel_timer()
        if self.current_question < len(self.quiz_data) - 1:
            self.current_question += 1
            self.load_question()
        else:
            self.show_results()

    def prev_question(self):
        self.cancel_timer()
        if self.current_question > 0:
            self.current_question -= 1
            self.load_question()

    # --- 3. RESULT SCREEN ---
    def show_results(self):
        self.cancel_timer()
        self.clear_window()

        self.score = sum(1 for i, ans in enumerate(self.user_answers) if ans == self.quiz_data[i]["answer"])
        percentage = (self.score / len(self.quiz_data)) * 100

        if percentage >= 80:
            grade, color = "Grade: A (Excellent! 🔥)", "#28a745"
        elif percentage >= 60:
            grade, color = "Grade: B (Good Job! 👍)", "#64FFDA"
        elif percentage >= 40:
            grade, color = "Grade: C (Needs Improvement 📚)", "orange"
        else:
            grade, color = "Grade: F (Fail ❌)", "#dc3545"

        tk.Label(self.root, text="Quiz Completed!", font=("Segoe UI", 22, "bold"), bg="#0A192F", fg="#FFFFFF").pack(pady=30)
        tk.Label(self.root, text=f"Player: {self.player_name}", font=("Segoe UI", 14), bg="#0A192F", fg="#8892B0").pack(pady=5)
        tk.Label(self.root, text=f"Your Score: {self.score} / {len(self.quiz_data)}", font=("Segoe UI", 16, "bold"), bg="#0A192F", fg="#64FFDA").pack(pady=10)
        tk.Label(self.root, text=grade, font=("Segoe UI", 16, "bold"), bg="#0A192F", fg=color).pack(pady=10)

        restart_btn = tk.Button(self.root, text="Restart Quiz", font=("Segoe UI", 12, "bold"), bg="#172A45", fg="#64FFDA", command=self.restart_quiz)
        restart_btn.pack(pady=30, ipadx=20, ipady=5)

    def restart_quiz(self):
        self.current_question = 0
        self.score = 0
        self.user_answers = [None] * len(self.quiz_data)
        self.create_welcome_screen()

    def exit_quiz(self):
        if messagebox.askyesno("Exit", "Are you sure you want to exit the quiz?"):
            self.root.destroy()

    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = QuizApp(root)
    root.mainloop()