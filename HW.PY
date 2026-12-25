from tkinter import Tk,Button,Text,Frame,RAISED,END
from tkinter.filedialog import askopenfilename,asksaveasfilename

window = Tk()
window.title("codingal letter editor")
window.geometry("600x700")
window.rowconfigure(0,minsize=800,weight=1)
window.columnconfigure(1,minsize=800,weight=1)

def open_file():
	"""open a file for to write """
	filepath = asksaveasfilename(
		filetypes=[("text files","*.txt"),("All files","*.")]
	)
	if not filepath:
		return
	txt_edit.delete(1.0,END)
	with open (filepath,"r")as input_file:
		text = input_file.read()
	txt_edit.insert(END,text)
	input_file.close()
	window.title(f"codingal letter writer {filepath}")

def save_file():
	filepath = asksaveasfilename(
		  defaultextension="txt",
		  filetypes=[("Text files","*.txt"),("all files","*.")]
	)
	if not filepath:
		return
	with open(filepath,"w")as ouput_file:
		text = txt_edit.get(0.1,END)
		ouput_file.write(text)
	window.title(f"codingal letter writer{filepath}")

txt_edit = Text(window)
fr_button = Frame(window,relief=RAISED,bd=2)
btn_open = Button(fr_button,text="open",command=open_file)
btn_save = Button(fr_button,text="save file..",command=save_file)

btn_open.grid(row=0,column=0,sticky="ew",padx=5,pady=5)
btn_save.grid(row=1,column=0,sticky="ew",padx=5)

fr_button.grid(row=0,column=0,sticky="ns")
txt_edit.grid(row=0,column=1,sticky="ns")

window.mainloop()