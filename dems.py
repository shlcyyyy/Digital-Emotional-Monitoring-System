import tkinter as tk                      # used to build the GUI window and components
from tkinter import messagebox, ttk        # messagebox = popup dialogs; ttk = stylish widgets
import json                                # used for reading/writing data in JSON format
from datetime import datetime              # used to get current date/time
import os                                  # used to check if files exist

# COLOR PALETTE (STARRY THEME)
# These color codes define the visual style of the interface
BG_DARK = "#0f0f23"          # (navy blue)
BG_MEDIUM = "#1a1a3e"        # (midnight blue)
BG_LIGHT = "#2d2d5a"         # (indigo)
ACCENT_GOLD = "#ffcc00"      # (vivid yellow)
ACCENT_BLUE = "#4a90d9"      # (sky blue)
TEXT_LIGHT = "#e8e8f0"       # (off-white)
TEXT_DIM = "#a0a0c0"         # (muted grey)
BTN_PRIMARY = "#3a6ea5"      # (steel blue)
BTN_HOVER = "#4a90d9"        # (sky blue)
BTN_EXIT = "#8b3a62"         # (muted magenta)
ENTRY_BG = "#1e1e4a"         # (slate blue)
ENTRY_FG = "#ffffff"         # (white)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_NAME = os.path.join(BASE_DIR, "emotions.json")  # filename for saving user data


QUOTES = {
    "Happy": "✨ Hold onto these moments, because they remind you that life, despite everything, still has beauty worth appreciating.",
    "Sad": "🌙 This feeling is temporary. Give yourself time, be gentle with your heart, and trust that brighter days are ahead.",
    "Stressed": "🌌 Breathe. One step at a time. You are stronger than the pressure you feel. This too shall pass.",
    "Calm": "💫 Peace is a quiet strength. Let this calmness be your anchor in the storms of life.",
    "Angry": "🔥 Pause before you react. You are in control. Understand it, don't suppress it. Channel it into something constructive."
}


def setup_styles():
    """Create custom combobox design for better look in dark theme."""
    style = ttk.Style()
    style.theme_use('clam')  # set ttk theme
    style.configure("Starry.TCombobox",
                    fieldbackground=ENTRY_BG,
                    background=BG_LIGHT,
                    foreground=ENTRY_FG,
                    arrowcolor=ACCENT_GOLD)
    style.map("Starry.TCombobox",
              fieldbackground=[('readonly', ENTRY_BG)],
              selectbackground=[('readonly', ACCENT_BLUE)],
              selectforeground=[('readonly', ENTRY_FG)])


def load_data():
    """Loads previously saved data from JSON file."""
    if not os.path.exists(FILE_NAME):  # check if file exists
        return {"students": []}        # return default structure if not found

    try:
        with open(FILE_NAME, "r") as file:
            data = json.load(file)        # open and read the file
    except:
        return {"students": []}        # if file is broken, return blank list

    # handle incorrect file format
    if isinstance(data, list):
        return {"students": data}
    if "students" not in data:
        return {"students": []}
    return data


def save_data(data):
    """Saves current emotion data to the JSON file."""
    print("Saving to:", FILE_NAME)

    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)  # indent=4 makes file readable


class EmotionApp:

    #INITIALIZER
    def __init__(self, root):
        """Initialize main window and all interface components."""
        self.root = root
        self.root.title("✦ D.E.M.S. ✦")       # window title
        self.root.state("zoomed")          # window size
        self.root.configure(bg=BG_DARK)        # background color
        self.root.resizable(True, True)      # disable resizing

        setup_styles()                         # apply the custom TTK themes

        # ----------------- HEADER SECTION -----------------
        self.main = tk.Frame(root, bg=BG_DARK)
        self.main.pack(fill="both", expand=True, padx=20, pady=20)

        # top header container
        self.header_frame = tk.Frame(self.main, bg=BG_MEDIUM, pady=15)
        self.header_frame.pack(fill="x", pady=(0, 20))

        # app title
        tk.Label(self.header_frame,
                 text="✦ D.E.M.S. ✦",
                 font=("Georgia", 32, "bold"),
                 fg=ACCENT_GOLD,
                 bg=BG_MEDIUM).pack()

        # subtitle text
        tk.Label(self.header_frame,
                 text="Digital Emotional Monitoring System",
                 bg=BG_MEDIUM,
                 fg=TEXT_DIM,
                 font=("Segoe UI", 11, "italic")).pack(pady=(5, 0))

        # FORM SECTION
        # main frame for form inputs
        self.form_container = tk.Frame(self.main, bg=BG_LIGHT, padx=30, pady=10)
        self.form_container.pack(pady=5)

        self.form = tk.Frame(self.form_container, bg=BG_LIGHT)
        self.form.pack()

        # form title
        tk.Label(self.form,
                 text="🌟 Log Your Emotion",
                 font=("Segoe UI", 14, "bold"),
                 fg=ACCENT_GOLD,
                 bg=BG_LIGHT).grid(row=0, column=0, columnspan=2, pady=(0, 20))

        # Student Name field
        tk.Label(self.form,
                 text="Student Name",
                 font=("Segoe UI", 11),
                 fg=TEXT_LIGHT,
                 bg=BG_LIGHT).grid(row=1, column=0, pady=12, sticky="e", padx=(0, 15))

        # Textbox for student name input
        self.name_entry = tk.Entry(self.form,
                                   font=("Segoe UI", 11),
                                   bg=ENTRY_BG,
                                   fg=ENTRY_FG,
                                   insertbackground=ACCENT_GOLD,
                                   relief="flat",
                                   width=25)
        self.name_entry.grid(row=1, column=1, pady=12, ipady=5)

        # Emotion selection (dropdown)
        tk.Label(self.form,
                 text="Emotion",
                 font=("Segoe UI", 11),
                 fg=TEXT_LIGHT,
                 bg=BG_LIGHT).grid(row=2, column=0, pady=12, sticky="e", padx=(0, 15))

        self.emotion_cb = ttk.Combobox(self.form,
                                        values=list(QUOTES.keys()),
                                        style="Starry.TCombobox",
                                        font=("Segoe UI", 11),
                                        width=23,
                                        state="readonly")
        self.emotion_cb.grid(row=2, column=1, pady=12)

        # Intensity (1–10 dropdown)
        tk.Label(self.form,
                 text="Intensity",
                 font=("Segoe UI", 11),
                 fg=TEXT_LIGHT,
                 bg=BG_LIGHT).grid(row=3, column=0, pady=12, sticky="e", padx=(0, 15))

        self.intensity_cb = ttk.Combobox(self.form,
                                          values=list(range(1, 11)),  # numerical values 1–10
                                          style="Starry.TCombobox",
                                          font=("Segoe UI", 11),
                                          width=23,
                                          state="readonly")
        self.intensity_cb.grid(row=3, column=1, pady=12)

        # Reflection (multi-line text area)
        tk.Label(self.form,
                 text="Reflection",
                 font=("Segoe UI", 11),
                 fg=TEXT_LIGHT,
                 bg=BG_LIGHT).grid(row=4, column=0, pady=12, sticky="ne", padx=(0, 15))

        # multi-line input box for students’ notes
        self.reflection_text = tk.Text(self.form,
                                        height=5,
                                        width=25,
                                        font=("Segoe UI", 11),
                                        bg=ENTRY_BG,
                                        fg=ENTRY_FG,
                                        insertbackground=ACCENT_GOLD,
                                        relief="flat",
                                        wrap="word")
        self.reflection_text.grid(row=4, column=1, pady=12)

        # BUTTONS SECTION
        self.btn_frame = tk.Frame(self.main, bg=BG_DARK)
        self.btn_frame.pack(pady=25)

        # shared button style
        button_config = {
            "font": ("Segoe UI", 11, "bold"),
            "width": 12,
            "relief": "flat",
            "cursor": "hand2",
            "pady": 8
        }

        # Create four main buttons
        tk.Button(self.btn_frame, text="💾 Save",
                  bg=BTN_PRIMARY, fg=TEXT_LIGHT,
                  activebackground=BTN_HOVER,
                  activeforeground=TEXT_LIGHT,
                  command=self.record_emotion_entry, **button_config).grid(row=0, column=0, padx=8)

        tk.Button(self.btn_frame, text="📜 History",
                  bg=BTN_PRIMARY, fg=TEXT_LIGHT,
                  activebackground=BTN_HOVER,
                  activeforeground=TEXT_LIGHT,
                  command=self.view_emotion_history, **button_config).grid(row=0, column=1, padx=8)

        tk.Button(self.btn_frame, text="📊 Analyze",
                  bg=BTN_PRIMARY, fg=TEXT_LIGHT,
                  activebackground=BTN_HOVER,
                  activeforeground=TEXT_LIGHT,
                  command=self.analyze_emotions, **button_config).grid(row=0, column=2, padx=8)

        tk.Button(self.btn_frame, text="✦ Exit",
                  bg=BTN_EXIT, fg=TEXT_LIGHT,
                  activebackground="#a04878",
                  activeforeground=TEXT_LIGHT,
                  command=root.quit, **button_config).grid(row=0, column=3, padx=8)


    # SAVE DATA FUNCTION
    def record_emotion_entry(self):
        """Save the user's emotional entry to the JSON file."""
        # get user input
        name = self.name_entry.get().strip()
        emotion = self.emotion_cb.get()
        intensity = self.intensity_cb.get()
        reflection = self.reflection_text.get("1.0", tk.END).strip()

        # validation: check if fields are filled
        if not name or not emotion or not intensity:
            messagebox.showerror("Error", "Please complete all fields")
            return

        # ensure intensity is a number
        try:
            intensity = int(intensity)
        except:
            messagebox.showerror("Error", "Intensity must be a number")
            return

        data = load_data()  # load existing data

        # new entry object
        entry = {
            "date": datetime.now().strftime("%Y-%m-%d"),
            "emotion": emotion,
            "intensity": intensity,
            "reflection": reflection
        }

        # find student in data
        found = False
        for student in data["students"]:
            if student["name"].lower() == name.lower():
                student["entries"].append(entry)
                found = True
                break

        # if student doesn't exist yet — create one
        if not found:
            data["students"].append({"name": name, "entries": [entry]})

        save_data(data)  # write the new data
        messagebox.showinfo("Saved ✨", f"Entry saved!\n\n{QUOTES.get(emotion, '')}")

        # check for emotion pattern
        self.emotion_alerts(name)

    # EMOTION ALERT SYSTEM
    def emotion_alerts(self, name):
        """Detect repeated emotional patterns and show alerts."""
        data = load_data()

        for student in data["students"]:
            if student["name"].lower() == name.lower():
                entries = student["entries"]

                # requires at least 3 records to analyze
                if len(entries) < 3:
                    return

                # get latest 3 emotions
                recent = entries[-3:]
                emotions = [e["emotion"] for e in recent]

                # count occurrence of each
                happy = emotions.count("Happy")
                calm = emotions.count("Calm")
                sad = emotions.count("Sad")
                angry = emotions.count("Angry")
                stressed = emotions.count("Stressed")

                # show pattern-based message
                if happy >= 3:
                    messagebox.showinfo("🎉 Great Mood!", "You've been feeling happy consistently lately, and that’s a wonderful sign of emotional balance and positivity. Keep nurturing the things and experiences that bring you joy. Remember, maintaining this positive state can also inspire others around you. Continue spreading good energy and take time to appreciate these moments.✨")
                    return
                if calm >= 3:
                    messagebox.showinfo("🕊️ Balanced Mind!", "You have been experiencing a steady and calm emotional state lately, which reflects strong emotional balance and control. This shows that you are managing your feelings well and maintaining inner peace. Continue practicing habits that support your well-being, such as staying mindful, taking breaks, and keeping a positive mindset. Maintaining this balance is important for long-term emotional health. 🌙")
                    return
                if sad >= 3:
                    messagebox.showwarning("💙 Gentle Reminder!", "You seem to have been feeling sad recently, and that is completely valid and normal. Everyone experiences moments like this, and it does not define who you are. This message serves as a reminder to take care of yourself, slow down if needed, and give yourself time to rest and recover emotionally. It may also help to talk to someone you trust or do activities that make you feel even a little bit better. Remember, your feelings matter, and brighter moments can come again. 🌌")
                    return
                if angry >= 3:
                    messagebox.showwarning("🔥 Alert!", "You seem to have been feeling angry lately, and it’s important to acknowledge this emotion without judgment. Anger is a natural feeling, but it can become overwhelming when not managed properly. This is a reminder to pause for a moment, take a deep breath, and give yourself time to calm down before reacting. Try to step away from stressful situations if possible and allow yourself to reset emotionally. Remember that responding with a clear mind is always better than reacting in the heat of the moment. Take care of yourself and give your mind time to rest.")
                    return
                if stressed >= 3:
                    messagebox.showwarning("⚠️ Alert!", "You seem to be feeling stressed lately, and it’s important to acknowledge that your mind may be under pressure. Stress is a normal response to challenges, but when it becomes too much, it can affect your focus, mood, and overall well-being. This is a reminder to pause for a moment, take a break, and give yourself time to rest and breathe. Try to step away from overwhelming tasks, even briefly, and allow your mind to reset. Taking care of yourself is not a weakness, but an important part of maintaining balance. If the stress continues or becomes difficult to manage, it is also important to consider seeking support from trusted people or professional guidance, such as counselors or mental health professionals. ✨")
                    return

    # HISTORY WINDOW
    def view_emotion_history(self):
        """Opens a new window showing all past emotion records."""
        name = self.name_entry.get().strip()
        data = load_data()

        for student in data["students"]:
            if student["name"].lower() == name.lower():

                # create separate window
                win = tk.Toplevel(self.root)
                win.title("✦ Emotion History ✦")
                win.state("zoomed")
                win.configure(bg=BG_DARK)
                win.resizable(True, True)

                # Header Panel
                header = tk.Frame(win, bg=BG_MEDIUM, pady=12)
                header.pack(fill="x")

                # History title
                tk.Label(header,
                         text=f"✦ History for {student['name']} ✦",
                         font=("Georgia", 18, "bold"),
                         fg=ACCENT_GOLD,
                         bg=BG_MEDIUM).pack()

                # Scrollable area for all entries
                container = tk.Frame(win, bg=BG_DARK)
                container.pack(fill="both", expand=True, padx=15, pady=15)

                canvas = tk.Canvas(container, bg=BG_DARK, highlightthickness=0)
                scrollbar = tk.Scrollbar(container, orient="vertical", command=canvas.yview)
                scrollable_frame = tk.Frame(canvas, bg=BG_DARK)

                # updates scrollbar area dynamically
                scrollable_frame.bind(
                    "<Configure>",
                    lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
                )
                canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
                canvas.configure(yscrollcommand=scrollbar.set)

                canvas.pack(side="left", fill="both", expand=True)
                scrollbar.pack(side="right", fill="y")

                # show entries (most recent first)
                if len(student["entries"]) == 0:
                    tk.Label(scrollable_frame,
                             text="No entries yet 🌙",
                             font=("Segoe UI", 12),
                             fg=TEXT_DIM,
                             bg=BG_DARK).pack(pady=20)
                else:
                    for e in reversed(student["entries"]):
                        # "card" for each entry
                        entry_frame = tk.Frame(scrollable_frame, bg=BG_LIGHT, padx=15, pady=12)
                        entry_frame.pack(fill="x", pady=8, padx=5)

                        header_text = f"📅 {e['date']}  •  {e['emotion']}  •  Intensity: {e['intensity']}/10"
                        tk.Label(entry_frame,
                                 text=header_text,
                                 font=("Segoe UI", 11, "bold"),
                                 fg=ACCENT_BLUE,
                                 bg=BG_LIGHT,
                                 anchor="w").pack(fill="x")

                        # Reflection display
                        if e['reflection']:
                            tk.Label(entry_frame,
                                     text=f"💭 {e['reflection']}",
                                     font=("Segoe UI", 10),
                                     fg=TEXT_LIGHT,
                                     bg=BG_LIGHT,
                                     anchor="w",
                                     wraplength=480,
                                     justify="left").pack(fill="x", pady=(5, 0))

                # Close button at bottom
                btn_frame = tk.Frame(win, bg=BG_DARK, pady=15)
                btn_frame.pack(fill="x")

                tk.Button(btn_frame,
                          text="✦ Close",
                          font=("Segoe UI", 11, "bold"),
                          bg=BTN_EXIT,
                          fg=TEXT_LIGHT,
                          activebackground="#a04878",
                          activeforeground=TEXT_LIGHT,
                          relief="flat",
                          cursor="hand2",
                          width=15,
                          pady=8,
                          command=win.destroy).pack()
                return

        messagebox.showerror("Error", "No records found for this name")

    # ANALYZE FUNCTION
    def analyze_emotions(self):
        """Calculate emotion intensity trend and most frequent emotion."""
        name = self.name_entry.get().strip()
        data = load_data()

        for student in data["students"]:
            if student["name"].lower() == name.lower():
                entries = student["entries"]

                # prevent analysis when no data yet
                if len(entries) == 0:
                    messagebox.showerror("Error", "No data available")
                    return

                # average intensity
                avg = sum(e["intensity"] for e in entries) / len(entries)

                # classify average intensity level
                if avg < 4:
                    trend = "🌙 Low Intensity — calm phase" # 1-3
                elif avg < 7:
                    trend = "⭐ Moderate Intensity — balanced" # 4-6
                else:
                    trend = "✨ High Intensity — strong emotions" # 7-10

                # find most frequent emotion
                emotion_counts = {}
                for e in entries:
                    emotion_counts[e["emotion"]] = emotion_counts.get(e["emotion"], 0) + 1
                most_common = max(emotion_counts, key=emotion_counts.get)

                # show results
                messagebox.showinfo("✦ Analysis ✦",
                                    f"📊 Total Entries: {len(entries)}\n"
                                    f"📈 Average Intensity: {avg:.2f}/10\n"
                                    f"🎯 Trend: {trend}\n"
                                    f"💫 Most Frequent: {most_common}")
                return

        messagebox.showerror("Error", "User not found")

def create_summary(self):
    """Generate a simple summary of emotional data."""
    name = self.name_entry.get().strip()
    data = load_data()

    for student in data["students"]:
        if student["name"].lower() == name.lower():
            entries = student["entries"]

            if not entries:
                messagebox.showerror("Error", "No data available")
                return

            summary = f"Summary for {name}\n\nTotal Entries: {len(entries)}"

            messagebox.showinfo("Summary", summary)
            return

    messagebox.showerror("Error", "User not found")

# PROGRAM ENTRY POINT
# Create and launch the application
if __name__ == "__main__":
    root = tk.Tk()
    app = EmotionApp(root)
    root.mainloop()

# record emotional entry, view emotional history, analayze emotions, create summary
# record emotional entry - allows user to input name, emotion, intensity and reflection
# view emotional history - allows to view history, stored in json file, included ang date, emotion, intensity and journal
# analyze emotions - total entry, avg intensity calculation, intensity trend classification, most frequent emotion
# create summary - total entry calculation