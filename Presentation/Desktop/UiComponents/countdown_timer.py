from ttkbootstrap import Frame,Label


class Timer(Frame):
    def __init__(self,parent,button):
        super().__init__(parent)
        self.button = button
        self.label = Label(self)
        self.label.grid(row=0,column=0)
        self.remaining = 60

        self.grid_columnconfigure(0,weight=1)


    def start(self):
        self.button.config(state="disabled")
        self.label.grid(row=0,column=0,sticky="news")
        self.remaining = 60
        self.count_down()

    def count_down(self):
        if self.remaining > 0:
            self.label.config(text=f"resend in {self.remaining} ",foreground="gray")
            self.remaining -= 1
            self.after(1000,self.count_down)
        else:
            self.label.config(text="")
            self.button.config(state="normal")