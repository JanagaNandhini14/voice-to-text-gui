import speech_recognition as sr
import tkinter as tk
from tkinter import messagebox, filedialog
import threading

# Function to recognize speech
def recognize_speech():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        status_label.config(text="🎤 Listening...")
        try:
            audio = recognizer.listen(source, timeout=5)
            text = recognizer.recognize_google(audio)
            text_box.insert(tk.END, text + "\n")
            status_label.config(text="✅ Speech recognized!")
        except sr.UnknownValueError:
            status_label.config(text="❌ Could not understand audio")
        except sr.RequestError:
            status_label.config(text="❌ Could not connect to service")
        except sr.WaitTimeoutError:
            status_label.config(text="⏳ Listening timed out")

# Function to start recognition in a thread
def start_listening():
    threading.Thread(target=recognize_speech).start()

# Function to save transcribed text
def save_text():
    text_data = text_box.get("1.0", tk.END)
    if text_data.strip():
        file_path = filedialog.asksaveasfilename(defaultextension=".txt",
                                                 filetypes=[("Text Files", "*.txt")])
        if file_path:
            with open(file_path, "w", encoding="utf-8") as file:
                file.write(text_data)
            messagebox.showinfo("Saved", "Text saved successfully!")
    else:
        messagebox.showwarning("Warning", "No text to save.")

# GUI setup
root = tk.Tk()
root.title("🎤 Voice to Text Converter")
root.geometry("500x400")

status_label = tk.Label(root, text="Click 'Start Listening' to speak", fg="blue", font=("Arial", 12))
status_label.pack(pady=10)

text_box = tk.Text(root, height=15, wrap=tk.WORD, font=("Arial", 12))
text_box.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

frame = tk.Frame(root)
frame.pack(pady=10)

start_btn = tk.Button(frame, text="🎙 Start Listening", command=start_listening, bg="green", fg="white", font=("Arial", 12))
start_btn.grid(row=0, column=0, padx=5)

save_btn = tk.Button(frame, text="💾 Save Text", command=save_text, bg="blue", fg="white", font=("Arial", 12))
save_btn.grid(row=0, column=1, padx=5)

root.mainloop()
