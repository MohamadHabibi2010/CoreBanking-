from ttkbootstrap import Frame,Entry ,StringVar


class UserName(Frame):
    def __init__(self,parent):
        super().__init__(parent)

        self.columnconfigure(0, weight=1)


        self.placeholder=" Username"

        self.var = StringVar()

        self.user_entry=Entry(self,textvariable=self.var, bootstyle="primary")
        self.user_entry.grid(column=0,row=0,sticky="we")

        self.user_entry.bind("<FocusIn>", lambda e: self.entry_focusin(e))
        self.user_entry.bind("<FocusOut>", lambda e: self.entry_focusout(e))


    def add_last_username(self,username):
        if username:
            self.var.set(username)
        else:
            self.entry_focusout(None)

    def entry_focusin(self,event):
        if self.user_entry.get() == self.placeholder:
            self.var.set("")
            self.user_entry.config(foreground="")

    def entry_focusout(self,event):
        if self.user_entry.get() =="":
            self.var.set(self.placeholder)
            self.user_entry.config(foreground="gray")


    def get(self):
        value = self.var.get()
        if value == self.placeholder:
            return " "
        return value


