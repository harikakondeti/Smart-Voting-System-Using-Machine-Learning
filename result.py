
import tkinter as tk
from collections import Counter
from tkinter import Message ,Text, Canvas
import cv2,os
import shutil
import csv
import numpy as np
from PIL import Image, ImageTk
import pandas as pd
import datetime
import time
import tkinter.ttk as ttk
import tkinter.font as font
from tkinter import StringVar
from tkinter import OptionMenu
from tkinter import Label
from tkinter import messagebox
import smtplib
import random
import re
'''
window = tk.Tk()
#helv36 = tk.Font(family='Helvetica', size=36, weight='bold')
window.title("Smart Voting System REGISTRATION Page")
width= window.winfo_screenwidth() 
height= window.winfo_screenheight()
window.geometry("%dx%d" % (width, height))
w = Canvas(window, width=width, height=height)
w.pack()
#w.create_line(350, 150, 350, 800, fill="#476042", width=3)

dialog_title = 'QUIT'
dialog_text = 'Are you sure?'
#answer = messagebox.askquestion(dialog_title, dialog_text)
 
#window.geometry('1280x720')
window.configure(background='blue')

#window.attributes('-fullscreen', True)

window.grid_rowconfigure(0, weight=1)
window.grid_columnconfigure(0, weight=1)





message = tk.Label(window, text="  Result  " ,bg="#000080"  ,fg="white"  ,width=50  ,height=3,font=('times', 30, 'italic bold underline')) 

message.place(x=100, y=20)'''
count_string = "" 

def count_candidates():
    filename = 'C:/Users/Hemalatha/OneDrive/Desktop/Smart-Voting-System-main/Votes/Votes.csv'

    with open(filename, 'r') as file:
        csv_reader = csv.reader(file)
        next(csv_reader)  # Skip the header row if it exists

        candidate_names = []
        for row in csv_reader:
           if len(row) >= 4:  # Check if the row has at least 4 columns (adjust the index accordingly)
              candidate_names.append(row[3])
    candidate_counts = Counter(candidate_names)

    count_string = ""
    for candidate, count in candidate_counts.items():
        count_string += f"{candidate}: {count}\n"
    text_widget.delete("1.0", tk.END)  # Clear the existing content
    text_widget.insert(tk.END, count_string)

# Create a Tkinter window
window = tk.Tk()
window.title("Candidate Counts")
width= window.winfo_screenwidth() 
height= window.winfo_screenheight()
window.geometry("%dx%d" % (width, height))
dialog_title = 'QUIT'
dialog_text = 'Are you sure?'

#window.configure(background='white')

#window.attributes('-fullscreen', True)

window.grid_rowconfigure(0, weight=1)
window.grid_columnconfigure(0, weight=1)



# Create a text widget to display the candidate counts
text_widget = tk.Text(window)
text_widget.pack()

# Create a button to trigger counting the candidates
count_button = tk.Button(window, text="Count Candidates", command=count_candidates)
count_button.pack()

window.mainloop()

'''
lbl = tk.Label(window, text="NOTA",width=20  ,height=2  ,fg="red"  ,bg="yellow" ,font=('times', 15, ' bold ') ) 
lbl.place(x=400, y=180)

lbl2 = tk.Label(window, text="Canditate1",width=20  ,height=2  ,fg="red"  ,bg="yellow" ,font=('times', 15, ' bold ') ) 
lbl2.place(x=400, y=260)
lbl3 = tk.Label(window, text="Canditate2",width=20  ,height=2  ,fg="red"  ,bg="yellow" ,font=('times', 15, ' bold ') ) 
lbl3.place(x=400, y=340)
lbl4 = tk.Label(window, text="Canditate3",width=20  ,height=2  ,fg="red"  ,bg="yellow" ,font=('times', 15, ' bold ') ) 
lbl4.place(x=400, y=420)


lbl4 = tk.Label(window, text="Candidate4",width=20  ,height=2  ,fg="red"  ,bg="yellow" ,font=('times', 15, ' bold ') ) 
lbl4.place(x=400, y=490)


window.mainloop()
'''


