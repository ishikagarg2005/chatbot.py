import tkinter as tk
from tkinter import scrolledtext
import re

# Response function (fixed)
def get_respond(user_input):
    user_input = user_input.lower()

    if re.search(r"\b(hi|hello|hey|yo|what's up)\b", user_input):
        return "Hello!"
    elif re.search(r"how are you|how r u", user_input):
        return "I am doing great, thanks for asking!"
    elif re.search(r"\b(bye|goodbye|see you)\b", user_input):
        return "Goodbye! Talk to you later!" 
    elif re.search(r"my name is (\w+)", user_input):
        name = re.search(r"my name is (\w+)", user_input).group(1)
        return f"Nice to meet you, {name.capitalize()}!"
    elif re.search(r"\b(sad|tired|depressed|upset)\b", user_input):
        return "I am here if you need to talk to someone."
    elif re.search(r"\b(happy|great|awesome|excited|joyful)\b", user_input):
        return "Yay! I am glad you are feeling good."
    else:
        return "I did not get that."

# Send message function
def send_message(event=None):
    user_input = entry.get().strip()
    if user_input == "":
        return 
    chat_log.config(state=tk.NORMAL)
    chat_log.insert(tk.END, f"You: {user_input}\n")
    response = get_respond(user_input)
    chat_log.insert(tk.END, f"Bot: {response}\n\n")
    chat_log.config(state=tk.DISABLED)
    chat_log.see(tk.END)
    entry.delete(0, tk.END)

# GUI setup
root = tk.Tk()
root.title("Your Mini Chatbot 🤖")
root.geometry("420x500")

chat_log = scrolledtext.ScrolledText(root, wrap=tk.WORD, font=("Arial", 12))
chat_log.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
chat_log.insert(tk.END, "Bot: Hello! I am your chatbot. How can I help you?\n\n")
chat_log.config(state=tk.DISABLED)

entry_frame = tk.Frame(root)
entry_frame.pack(pady=5, fill=tk.X)

entry = tk.Entry(entry_frame, font=("Arial", 12))
entry.pack(side=tk.LEFT, fill=tk.X, padx=10, pady=5, expand=True)
entry.bind("<Return>", send_message)

send_button = tk.Button(entry_frame, text="Send", font=("Arial", 12), command=send_message)
send_button.pack(side=tk.RIGHT, padx=10)

root.mainloop()
