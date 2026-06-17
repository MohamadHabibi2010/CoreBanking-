from ttkbootstrap import Entry, Frame , Button

class PassEntry(Frame):
    def __init__(self, parent):
        super().__init__(parent)

        self.password = ""

        self.columnconfigure(0, weight=1)

        self.container = Frame(self,bootstyle="primary")
        self.container.grid(row=0,column=0,sticky="nsew")

        self.container.columnconfigure(0, weight=1)

        self.placeholder = "password"

        self.pass_entry = Entry(self.container,bootstyle="primary",foreground="gray")
        self.pass_entry.grid(row=0, column=0, sticky="we")

        self.show_btn = Button(self,bootstyle="primary-outline",text="👁",command=self.pass_show_clicked)
        self.show_btn.grid(row=0, column=1, sticky="we")


        self.pass_entry.bind("<FocusIn>",lambda e : self.pass_entry_focus(e))
        self.pass_entry.bind("<FocusOut>",lambda e : self.pass_entry_focusout(e))

        self.pass_entry.insert(0,"mohamadhabibi")

    def pass_entry_focus(self,event):
        if self.pass_entry.get() == self.placeholder:
            self.pass_entry.delete(0,"end")
            self.pass_entry.config(show="*")
            self.pass_entry.config(foreground="")

    def pass_entry_focusout(self,event):
        if self.pass_entry.get() == "":
            self.pass_entry.insert(0,self.placeholder)
            self.pass_entry.config(show="")
            self.pass_entry.config(foreground="gray")

    def pass_show_clicked(self):
        if self.pass_entry.cget('show') == "*" :
            self.pass_entry.config(show="")

        elif self.pass_entry.cget('show') == "" and self.pass_entry.get() != self.placeholder :
            self.pass_entry.config(show="*")


    def get(self):
        value = self.pass_entry.get()
        if value== self.placeholder:
            return " "
        return value


class RegisterPassEntry(Frame):
    def __init__(self, parent):
        super().__init__(parent)

        self.password = ""

        self.columnconfigure(0, weight=1)

        self.placeholder = " password"
        self.confirm_holder = "Confirm password"

        self.pass_entry = Entry(self,bootstyle="primary",foreground="gray")
        self.pass_entry.grid(row=0, column=0,pady=(0,20), sticky="we")

        self.confirm_entry = Entry(self,bootstyle="primary",foreground="gray")
        self.confirm_entry.grid(row=1, column=0, sticky="we")

        self.pass_show_btn = Button(self,bootstyle="primary-outline",text="👁",command=lambda :self.btn_clicked(self.pass_entry))
        self.pass_show_btn.grid(row=0, column=1, sticky="we",pady=(0,20))

        self.confirm_pass_show_btn = Button(self,bootstyle="primary-outline",text="👁",command=lambda :self.btn_clicked(self.confirm_entry))
        self.confirm_pass_show_btn.grid(row=1, column=1, sticky="we")


        self.pass_entry.insert(0,self.placeholder)
        self.confirm_entry.insert(0,self.confirm_holder)

        self.pass_entry.bind("<FocusIn>",lambda e : self.pass_entry_focus(e))
        self.pass_entry.bind("<FocusOut>",lambda e : self.pass_entry_focusout(e))

        self.confirm_entry.bind("<FocusIn>",lambda e : self.confirm_entry_focus(e))
        self.confirm_entry.bind("<FocusOut>",lambda e : self.confirm_entry_focusout(e))

        self.pass_entry_focusout(None)
        self.confirm_entry_focusout(None)

    def pass_entry_focus(self,event):
        if self.pass_entry.get() == self.placeholder:
            self.pass_entry.delete(0,"end")
            self.pass_entry.config(show="*")
            self.pass_entry.config(foreground="")

    def pass_entry_focusout(self,event):
        if self.pass_entry.get() == "":
            self.pass_entry.insert(0,self.placeholder)
            self.pass_entry.config(show="")
            self.pass_entry.config(foreground="gray")

    def confirm_entry_focus(self,event):
        if self.confirm_entry.get() == self.confirm_holder:
            self.confirm_entry.delete(0,"end")
            self.confirm_entry.config(show="*")
            self.confirm_entry.config(foreground="")

    def confirm_entry_focusout(self,event):
        if self.confirm_entry.get() == "":
            self.confirm_entry.insert(0,self.confirm_holder)
            self.confirm_entry.config(show="")
            self.confirm_entry.config(foreground="gray")


    def btn_clicked(self,entry):
        if entry.cget('show') == "*" :
            entry.config(show="")

        elif entry.cget('show') == "" and entry.get() != self.placeholder and entry.get() != self.confirm_holder :
            entry.config(show="*")

    def get(self):
        value = self.pass_entry.get()
        if value== self.placeholder:
            return " "
        return value

    def get_confirm(self):
        value = self.confirm_entry.get()
        if value == self.confirm_holder :
            return " "
        return value

