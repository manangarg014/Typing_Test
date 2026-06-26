import tkinter as tk
import time
import random

passageList = [
    "The sun rises in the morning and sets in the evening. Birds fly high in the blue sky. A cat sleeps on the soft rug. Water flows down the river. People walk on the sidewalk. It is a nice day for a walk.",

    "Coding is the art of telling a computer what to do. Every program starts with a single line. With practice and patience anyone can learn to build something great. The best way to learn is to make mistakes and fix them one by one.",

    "The mountains stood tall against the evening sky. Snow covered the peaks like a white blanket. A small river ran through the valley below. Trees lined the path leading up to the old wooden cabin. Smoke rose slowly from the chimney into the cold air.",

    "A good book can take you to places you have never been. Stories teach us about life love and loss. Reading every day makes you a better thinker and a better writer. Pick up a book today and let your imagination run free.",

    "The internet changed the world forever. People can now talk to anyone across the globe in seconds. Information that once took weeks to find is now available in moments. Every day millions of people connect share and create online.",
]

passage = random.choice(passageList)
words=passage.split()
start_time=None #not started yet
timer_running=False #timer is not running 

#=============================================================================back-end

def check():
    typed = entry.get()

    if typed == passage:
        print("Perfect!")
    else:
        print("Not Correct")



def start_timer():
    global start_time, timer_running #getting outOfScope variables
    start_time=time.time() #exact moment
    timer_running=True
    update_timer()

def update_timer():
    if timer_running:
        elapsed=time.time()-start_time
        timer_label.config(text=f"Time: {elapsed:.2f}s") #config kerta he /update 2f 2 decimal places 
        window.after(100,update_timer) #call update again and again every 100ms

def on_key_release(event):
    global start_time
    typed=entry.get()
    if start_time is None and len(typed)>0:
        start_timer()

    #right wrong updates 
    text_display.config(state="normal") #enables again for editing

    """"now below will clear the current tags"""
    text_display.tag_remove("correct","1.0","end")
    text_display.tag_remove("wrong","1.0","end")

    """"range=till we typed, full passage length"""
    for i in range(min(len(typed),len(passage))):
        if typed[i]==passage[i]:
            text_display.tag_add("correct",f"1.{i}",f"1.{i+1}") #color exactly one character
        else:
            text_display.tag_add("wrong",f"1.{i}",f"1.{i+1}")
    text_display.config(state="disabled") # disable again to stop editing


    """checks and returns boolean list of correct and incorrect words"""

    if len(typed) > 0:
        correct_chars = sum(1 for i in range(min(len(typed), len(passage))) if typed[i] == passage[i])
        accuracy = (correct_chars / len(typed)) * 100
        accuracy_label.config(text=f"Accuracy : {accuracy:.1f}%")

    """WPM: text_display"""
    if typed == passage:  # after completion
        global timer_running
        timer_running = False
        elapsed = time.time() - start_time
        wpm = len(words) / (elapsed / 60)
        wpm_label.config(text=f"WPM : {wpm:.1f}")

#------------------------------reset------------------
def reset():
    """resetting everything to start the count again """
    global passage, words, start_time, timer_running

    passage = random.choice(passageList)
    words = passage.split()
    start_time = None
    timer_running = False

    text_display.config(state="normal") #unlock txt again 
    text_display.delete("1.0", "end")# delete old passage
    text_display.insert("1.0", passage) #insert new passage
    text_display.config(state="disabled")#lock it again

    entry.delete(0, "end") #clears typing txt box
    timer_label.config(text="Time : 0.00s")
    wpm_label.config(text="WPM : 0")
    accuracy_label.config(text="Accuracy : 100%")
#=============================================================================front-end 
window=tk.Tk()

window.title("Typing Test")
window.geometry("1920x1080")
window.config(bg="#1e1e2e")

#------------------------------------------------------------------------------passage display
text_display = tk.Text(
    window,
    font=("Consolas",24),
    height=6,
    width=80,
    wrap="word" # txt dont get cut off
)

text_display.pack(pady=30)
text_display.insert("1.0", passage) #1.0 line one very start of the txt
text_display.config(state="disabled",bg="#313244",fg="#ffffff") # read only 
text_display.tag_config("correct", foreground="green")
text_display.tag_config("wrong", foreground="red")
#-----------------------------------------------------------------------------user entry box
entry = tk.Entry(
    window,
    font=("Consolas",24),
    width=40,
    insertbackground="white",
    bg="#45475a",
    fg="#ffffff"
)

entry.pack(pady=10)
entry.bind("<KeyRelease>", on_key_release) # on key release call "on_key_release" function
#------------------------------------------------------------------------------button
button = tk.Button(
    window,
    text="Check",
    font=("Arial",14),
    command=check
)
button.config(relief="flat",bg="#89b4fa",fg="#1e1e2e")
button.pack(pady=20)

# -------------------- Labels --------------------
#label just shows txt and cant interact with it 

#1 time
timer_label = tk.Label(window,
                       text="Time : 0.00",
                       font=("Arial", 14))
timer_label.config(bg="#1e1e2e",fg="#ffffff")
timer_label.pack()

#2 wpm
wpm_label = tk.Label(window,text="WPM : 0", font=("Arial", 14))
wpm_label.config(bg="#1e1e2e",fg="#ffffff")
wpm_label.pack()

#3 accuracy 
accuracy_label = tk.Label(window,text="Accuracy : 100%",font=("Arial", 14))
accuracy_label.config(bg="#1e1e2e",fg="#ffffff")
accuracy_label.pack()

#-----------------------------Reset Button--------------------
reset_button = tk.Button(
    window,
    text="New Passage",
    font=("Arial", 14),
    command=reset
)
reset_button.config(relief="flat",bg="#89b4fa",fg="#1e1e2e")
reset_button.pack(pady=10)

"""end of program"""
window.mainloop()