from ttkbootstrap import Frame,Entry,StringVar


class Number(Frame):
    def __init__(self,parent):
        super().__init__(parent)

        self.columnconfigure(0,weight=1)

        self.placeholder = " Phone Number"
        self.var = StringVar()
        self.var.set(self.placeholder)

        self.number_entry = Entry(self,bootstyle="primary",textvariable=self.var,foreground="gray")
        self.number_entry.grid(row=0,column=0,sticky="news")


        self.number_entry.bind("<KeyRelease>",self.check_number)
        self.number_entry.bind("<FocusIn>", lambda e: self.entry_focusin(e))
        self.number_entry.bind("<FocusOut>", lambda e: self.entry_focusout(e))

    def check_number(self,e):
        value = self.number_entry.get()

        digits = "".join(c for c in value if c.isdigit())

        digits = digits[:11]

        self.number_entry.delete(0,"end")
        self.number_entry.insert(0,digits)

    def entry_focusin(self, event):
        if self.number_entry.get() == self.placeholder:
            self.var.set("")
            self.number_entry.config(foreground="")

    def entry_focusout(self, event):
        if self.number_entry.get() == "":
            self.var.set(self.placeholder)
            self.number_entry.config(foreground="gray")

    def get(self):
        value = self.var.get()
        if value == self.placeholder:
            return " "
        return value


