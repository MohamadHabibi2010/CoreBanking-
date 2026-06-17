from ttkbootstrap import Frame,Entry,Label

class ConfirmCode(Frame):
    def __init__(self,parent,length=5):
        super().__init__(parent)

        self.columnconfigure(0,weight=1)

        self.length = length

        self.placeholder = "Enter the Code"

        self.code_entry = Entry(self,bootstyle="primary",width=14,foreground="gray")
        self.code_entry.grid(row=1,column=0,padx=(5,0),sticky='we')
        self.code_entry.insert(0,self.placeholder)

        self.code_entry.bind("<KeyRelease>", self.check_number)

        self.code_entry.bind("<FocusIn>", self.focusin)
        self.code_entry.bind("<FocusOut>", self.focusout)

        self.focusout(None)


    def focusin(self,e):
        if self.code_entry.get() == self.placeholder:
            self.code_entry.delete(0,"end")
            self.code_entry.config(foreground="")

    def focusout(self,e):
        if self.code_entry.get().strip() == "":
            self.code_entry.insert(0,self.placeholder)
            self.code_entry.config(foreground="gray")

    def check_number(self, e):
        value = self.code_entry.get()

        digits = "".join(c for c in value if c.isdigit())

        digits = digits[:self.length]

        self.code_entry.delete(0, "end")
        self.code_entry.insert(0, digits)

    def get(self):
        value =self.code_entry.get()
        if value == self.placeholder:
            return ""
        return value
