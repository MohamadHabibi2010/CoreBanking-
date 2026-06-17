from ttkbootstrap import Frame,Entry

class Email(Frame):
    def __init__(self,parent):
        super().__init__(parent)

        self.columnconfigure(0, weight=1)

        self.placeholder = " Email"

        self.email_entry=Entry(self, bootstyle="primary")
        self.email_entry.grid(column=0,row=1,sticky="we")

        self.email_entry.bind("<FocusIn>",  self.email_entry_focus)
        self.email_entry.bind("<FocusOut>",  self.email_entry_focusout)

        self.email_entry_focusout(None)

    def email_entry_focus(self, event=None):
        if self.email_entry.get() == self.placeholder:
            self.email_entry.delete(0, "end")
            self.email_entry.config(foreground="")

    def email_entry_focusout(self, event=None):
        if self.email_entry.get() == "":
            self.email_entry.insert(0, self.placeholder)
            self.email_entry.config(show="")
            self.email_entry.config(foreground="gray")

    def get(self):
        return self.email_entry.get()


