import customtkinter as ctk
import time
import threading
import pygame
import os
import json
from datetime import datetime
import pytz

pygame.init()

SAVE_FILE = "progress.json"

CAT_HAPPY = "cat_happy.png"
CAT_NORMAL = "cat_normal.png"
CAT_SAD = "cat_sad.png"

if not os.path.exists(SAVE_FILE):
    with open(SAVE_FILE, "w") as f:
        json.dump({}, f)

class PomodoroApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Pomodoro & To-Do List with Cat")
        self.geometry("500x700")
        self.resizable(False, False)
        self.configure(bg="#800000")

        self.time_left = 25 * 60
        self.timer_running = False
        self.pomodoro_count = 0  
        self.pomodoro_label = ctk.CTkLabel(self, text=f"Pomodoros: {self.pomodoro_count}", font=("Arial", 14), text_color="white")
        self.pomodoro_label.place(x=10, y=10)

        self.clock_label = ctk.CTkLabel(self, font=("Arial", 14), text_color="white")
        self.clock_label.place(x=10, y=40)
        self.update_time()

        self.title_label = ctk.CTkLabel(self, text="Pomodoro Timer", font=("Arial", 20, "bold"), text_color="#66FCF1")
        self.title_label.pack(pady=10)

        self.timer_label = ctk.CTkLabel(self, text=self.format_time(self.time_left), font=("Arial", 40), text_color="#F4D03F")
        self.timer_label.pack(pady=10)

        self.time_entry = ctk.CTkEntry(self, placeholder_text="Enter minutes...", width=150)
        self.time_entry.pack(pady=5)

        self.set_time_button = ctk.CTkButton(self, text="Set Time", command=self.set_pomodoro_time, fg_color="#4CAF50")
        self.set_time_button.pack(pady=5)

        self.start_button = ctk.CTkButton(self, text="Start", command=self.start_timer, fg_color="#45A29E")
        self.start_button.pack(pady=5)

        self.pause_button = ctk.CTkButton(self, text="Pause", command=self.pause_timer, fg_color="#FF5733")
        self.pause_button.pack(pady=5)

        self.reset_button = ctk.CTkButton(self, text="Reset", command=self.reset_timer, fg_color="#C70039")
        self.reset_button.pack(pady=5)

        self.cat_button = ctk.CTkButton(self, text="Check Cat Mood", command=self.open_cat_window, fg_color="#FFC107")
        self.cat_button.pack(pady=5)

       
        self.load_progress()

    def open_cat_window(self):
       cat_window = ctk.CTkToplevel(self)
       cat_window.title("Cat Mood")
       cat_window.geometry("300x300")

       mood_label = ctk.CTkLabel(cat_window, text="Your cat's mood will be displayed here.", font=("Arial", 14))
       mood_label.pack(pady=20)

    def load_progress(self):
        today = datetime.now().strftime("%Y-%m-%d")
        with open(SAVE_FILE, "r") as f:
            data = json.load(f)
        self.pomodoro_count = data.get(today, 0)
        self.pomodoro_label.configure(text=f"Pomodoros: {self.pomodoro_count}")

    def update_time(self):
        india_tz = pytz.timezone("Asia/Kolkata")
        current_time = datetime.now(india_tz).strftime("%I:%M:%S %p")
        self.clock_label.configure(text=f"Time: {current_time}")
        self.after(1000, self.update_time)

    def format_time(self, seconds):
        minutes = seconds // 60
        seconds = seconds % 60
        return f"{minutes:02}:{seconds:02}"

    def set_pomodoro_time(self):
        try:
            minutes = int(self.time_entry.get())
            if minutes > 0:
                self.time_left = minutes * 60
                self.timer_label.configure(text=self.format_time(self.time_left))
        except ValueError:
            pass

    def start_timer(self):
        if not self.timer_running:
            self.timer_running = True
            threading.Thread(target=self.countdown, daemon=True).start()

    def pause_timer(self):
        self.timer_running = False

    def reset_timer(self):
        self.timer_running = False
        self.time_left = 25 * 60
        self.timer_label.configure(text=self.format_time(self.time_left))

    def countdown(self):
        while self.timer_running and self.time_left > 0:
            time.sleep(1)
            self.time_left -= 1
            self.timer_label.configure(text=self.format_time(self.time_left))

        if self.time_left == 0:
            self.pomodoro_count += 1
            self.pomodoro_label.configure(text=f"Pomodoros: {self.pomodoro_count}")
            self.timer_label.configure(text="Time's up!", text_color="red")
            self.save_progress()

    def save_progress(self):
        today = datetime.now().strftime("%Y-%m-%d")
        with open(SAVE_FILE, "r") as f:
            data = json.load(f)
        data[today] = self.pomodoro_count
        with open(SAVE_FILE, "w") as f:
            json.dump(data, f)

    
if __name__ == "__main__":
    app = PomodoroApp()
    app.mainloop()
