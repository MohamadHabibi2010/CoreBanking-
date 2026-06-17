from ttkbootstrap import Frame,Entry

class Amount(Frame):
    def __init__(self,parent,length=15):
        super().__init__(parent)

        self.columnconfigure(0,weight=1)

        self.length = length

        self.placeholder = "Amount"

        self.amount_entry = Entry(self,bootstyle="primary",foreground="gray")
        self.amount_entry.grid(row=1,column=0,sticky='we')
        self.amount_entry.insert(0,self.placeholder)

        self.amount_entry.bind("<KeyRelease>", self.check_number)

        self.amount_entry.bind("<FocusIn>", self.focusin)
        self.amount_entry.bind("<FocusOut>", self.focusout)


    def focusin(self,e):
        if self.amount_entry.get() == self.placeholder:
            self.amount_entry.delete(0,"end")
            self.amount_entry.config(foreground="")

    def focusout(self,e):
        if self.amount_entry.get().strip() == "":
            self.amount_entry.insert(0,self.placeholder)
            self.amount_entry.config(foreground="gray")

    def check_number(self, e):
        value = self.amount_entry.get()

        digits = "".join(c for c in value if c.isdigit())

        digits = digits[:self.length]

        self.amount_entry.delete(0, "end")
        self.amount_entry.insert(0, digits)

    def get(self):
        value =self.amount_entry.get()
        if value == self.placeholder:
            return 0
        return float(value)
