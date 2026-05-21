import tkinter as tk
from tkinter import scrolledtext, messagebox, simpledialog
import datetime
import random

# ---------------- MAIN WINDOW ---------------- #

root = tk.Tk()

root.title("AI Realtime Chat Application")
root.geometry("1100x800")
root.config(bg="#0F172A")

# ---------------- USER LOGIN ---------------- #

username = simpledialog.askstring(
    "Login",
    "Enter Your Username"
)

if not username:
    username = "Guest User"

# ---------------- CHAT HISTORY ---------------- #

chat_history = []

# ---------------- BOT REPLIES ---------------- #

bot_replies = {
    "hello": [
        "Hello 👋 How are you?",
        "Hi there 😄",
        "Welcome to the AI Chat Application 🔥"
    ],

    "how are you": [
        "I'm doing great 😎",
        "Everything is working perfectly!",
        "Awesome as always 🔥"
    ],

    "bye": [
        "Goodbye 👋",
        "See you soon!",
        "Take care 😄"
    ],

    "time": [
        f"Current time is {datetime.datetime.now().strftime('%I:%M %p')}"
    ],

    "date": [
        f"Today's date is {datetime.datetime.now().strftime('%d %B %Y')}"
    ],

    "python": [
        "Python is a powerful programming language 🐍"
    ],

    "chatgpt": [
        "ChatGPT is an AI assistant developed by OpenAI 🤖"
    ]
}

# ---------------- GENERATE BOT RESPONSE ---------------- #

def generate_reply(message):

    for keyword in bot_replies:

        if keyword in message:

            return random.choice(bot_replies[keyword])

    default_responses = [
        "Interesting 😄",
        "Tell me more!",
        "That's awesome 🔥",
        "I understand 👍",
        "Cool 😎",
        "Nice message 👌"
    ]

    return random.choice(default_responses)

# ---------------- SEND MESSAGE ---------------- #

def send_message():

    user_message = entry_box.get()

    if user_message.strip() == "":
        return

    current_time = datetime.datetime.now().strftime("%I:%M %p")

    # USER MESSAGE

    user_chat = f"\n🟢 {username} [{current_time}]: {user_message}\n"

    chat_area.insert(tk.END, user_chat)

    chat_history.append(user_chat)

    # BOT REPLY

    reply = generate_reply(user_message.lower())

    bot_chat = f"🔵 AI Bot [{current_time}]: {reply}\n"

    chat_area.insert(tk.END, bot_chat)

    chat_history.append(bot_chat)

    # AUTO SCROLL

    chat_area.see(tk.END)

    # CLEAR ENTRY

    entry_box.delete(0, tk.END)

# ---------------- CLEAR CHAT ---------------- #

def clear_chat():

    chat_area.delete(1.0, tk.END)

# ---------------- SAVE CHAT ---------------- #

def save_chat():

    file = open("chat_history.txt", "w", encoding="utf-8")

    file.write(chat_area.get(1.0, tk.END))

    file.close()

    messagebox.showinfo(
        "Saved",
        "Chat history saved successfully!"
    )

# ---------------- ADD EMOJI ---------------- #

def add_emoji(emoji):

    entry_box.insert(tk.END, emoji)

# ---------------- TITLE ---------------- #

title = tk.Label(
    root,
    text="💬 AI Realtime Chat Application",
    font=("Arial", 30, "bold"),
    bg="#0F172A",
    fg="#38BDF8"
)

title.pack(pady=15)

# ---------------- SUBTITLE ---------------- #

subtitle = tk.Label(
    root,
    text="Advanced GUI Chat Application using Python & Tkinter",
    font=("Arial", 13),
    bg="#0F172A",
    fg="white"
)

subtitle.pack()

# ---------------- CHAT AREA ---------------- #

chat_area = scrolledtext.ScrolledText(
    root,
    width=120,
    height=28,
    font=("Arial", 12),
    bg="#1E293B",
    fg="white",
    insertbackground="white"
)

chat_area.pack(pady=20)

# ---------------- MESSAGE FRAME ---------------- #

message_frame = tk.Frame(
    root,
    bg="#0F172A"
)

message_frame.pack()

# ---------------- ENTRY BOX ---------------- #

entry_box = tk.Entry(
    message_frame,
    width=60,
    font=("Arial", 15),
    bg="#1E293B",
    fg="white",
    insertbackground="white"
)

entry_box.grid(row=0, column=0, padx=10)

# ---------------- SEND BUTTON ---------------- #

send_button = tk.Button(
    message_frame,
    text="📤 Send",
    font=("Arial", 14, "bold"),
    bg="#0EA5E9",
    fg="white",
    padx=18,
    pady=10,
    command=send_message
)

send_button.grid(row=0, column=1, padx=10)

# ---------------- CLEAR BUTTON ---------------- #

clear_button = tk.Button(
    message_frame,
    text="🗑 Clear",
    font=("Arial", 14, "bold"),
    bg="#EF4444",
    fg="white",
    padx=18,
    pady=10,
    command=clear_chat
)

clear_button.grid(row=0, column=2, padx=10)

# ---------------- SAVE BUTTON ---------------- #

save_button = tk.Button(
    message_frame,
    text="💾 Save Chat",
    font=("Arial", 14, "bold"),
    bg="#10B981",
    fg="white",
    padx=18,
    pady=10,
    command=save_chat
)

save_button.grid(row=0, column=3, padx=10)

# ---------------- EMOJI FRAME ---------------- #

emoji_frame = tk.Frame(
    root,
    bg="#0F172A"
)

emoji_frame.pack(pady=15)

emoji_list = ["😀", "😂", "😍", "🔥", "❤️", "👍", "🎉", "😎"]

for emoji in emoji_list:

    emoji_button = tk.Button(
        emoji_frame,
        text=emoji,
        font=("Arial", 14),
        width=3,
        command=lambda e=emoji: add_emoji(e)
    )

    emoji_button.pack(side="left", padx=5)

# ---------------- FOOTER ---------------- #

footer = tk.Label(
    root,
    text="Developed by Bayana Anusree",
    font=("Arial", 11),
    bg="#0F172A",
    fg="gray"
)

footer.pack(side="bottom", pady=10)

# ---------------- ENTER KEY SUPPORT ---------------- #

root.bind(
    '<Return>',
    lambda event: send_message()
)

# ---------------- RUN APP ---------------- #

root.mainloop()