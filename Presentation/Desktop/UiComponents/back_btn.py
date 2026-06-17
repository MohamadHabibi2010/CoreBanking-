from ttkbootstrap import Frame,Button

class BackBtn(Frame):
    def __init__(self,master,command):
        super().__init__(master)

        self.columnconfigure(0,weight=1)


        self.back_btn = Button(self,bootstyle="danger-outline",text="Back",command=command)
        self.back_btn.grid(row=0,column=0,ipadx=10, sticky="ew")