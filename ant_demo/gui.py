# -*- coding: utf-8 -*-
"""
Created on Sun Jul 13 09:57:47 2025

@author: neuro
"""

#####################################
# Dependencies
#####################################
# import mne
# from antio import read_cnt
# from antio.parser import read_triggers
# import pandas as pd
# import numpy as np
# import seaborn as sn
# from matplotlib import pyplot as plt
# from matplotlib.ticker import ScalarFormatter
import os
# import datetime
# from io import StringIO
import tkinter as tk
from tkinter import filedialog

from ant_demo import load_CNT

class CNTFileApp:
    def __init__(self, root):
        self.root = root
        self.file_path = None  # <-- store file path here
        self.last_dir = "."  # Start in current directory
        self.raw = None # MNE Raw file

        root.title("CNT File Selector")
        root.attributes("-topmost", True)
        root.lift()
        root.focus_force()

        self.open_button = tk.Button(root, text="Open .CNT file", command=self.open_file)
        self.open_button.pack(side=tk.LEFT, padx=10, pady=10)

        self.file_label = tk.Label(root, text="No file selected", anchor="w", width=80)
        self.file_label.pack(side=tk.LEFT, padx=10, pady=10)

        self.load_button = tk.Button(root, text="Load file", command=self.load_file)
        self.load_button.pack(side=tk.LEFT, padx=10, pady=10)

    def open_file(self):
        path = filedialog.askopenfilename(
            parent=self.root,
            title="Select a .CNT file",
            initialdir=self.last_dir,  # Start in current directory or the last one used
            filetypes=[("CNT files", "*.cnt")]  # Only allow .cnt files
        )
        if path:
            self.file_path = path
            self.last_dir = os.path.dirname(path)  # Update last-used dir
            self.file_label.config(text=path)
        else:
            self.file_label.config(text="No file selected")

    def load_file(self):
        if self.file_path:
            print(f"Now processing: {self.file_path}")
            self.raw = load_CNT(*os.path.split(self.file_path), preload=False)
        else:
            print("No file selected yet.")