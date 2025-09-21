"""
Main file to create root and close all windows on exiting the GUI

"""


from app import App
import time
import plot_utils
from gen_analyzer import GENAnalyzer

# close the console on closing tkinter window
def on_closing():
    root.destroy()
    sys.exit()

if __name__ == "__main__":
    import matplotlib
    matplotlib.use('TkAgg')
    
    import tkinter as tk
    from ttkthemes import ThemedTk
    import sys

    root = tk.Tk()
    root.protocol("WM_DELETE_WINDOW", on_closing)
    app = App(root)
    root.mainloop()
    
#pyinstaller --onefile --windowed --icon=gcmslogo.ico --name=GCMS_Plotter --add-data "gcmslogo.ico;." gcms_main.py
