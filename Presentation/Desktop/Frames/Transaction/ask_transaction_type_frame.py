from ttkbootstrap import Frame, Button
from Presentation.Desktop.UiComponents.back_btn import BackBtn



class TransactionTypeFrame(Frame):
    def __init__(self, parent,manager):
        super().__init__(parent)

        self.manager = manager

        self.grid_columnconfigure((0,2), weight=1)
        self.grid_columnconfigure(1,weight=2)

        self.back_btn = BackBtn(self,command=self.back_btn_clicked)
        self.back_btn.grid(row=0,column=0,sticky='w')

        self.deposit_btn =Button(self,text="DEPOSIT",bootstyle="success",command=self.deposit_btn_clicked)
        self.deposit_btn.grid(row=1,column=1,padx=10,pady=20,sticky='we')

        self.withdraw_btn = Button(self,text="WITHDRAW",bootstyle="warning",command=self.withdraw_btn_clicked)
        self.withdraw_btn.grid(row=2,column=1,padx=10,pady=20,sticky='we')

    def withdraw_btn_clicked(self):
        self.manager.withdraw_frame()

    def deposit_btn_clicked(self):
        self.manager.deposit_frame()

    def back_btn_clicked(self):
        self.manager.transaction_frame()
        self.destroy()