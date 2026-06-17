from ttkbootstrap import Frame, Button, Label, Entry,Combobox
from Presentation.Desktop.UiComponents.amount import Amount
from Common.DTO.transaction_dto import TransactionDTO
from Common.enums.transaction_type import TransactionType
from Presentation.Desktop.UiComponents.back_btn import BackBtn
from ttkbootstrap.dialogs import Messagebox


class Withdraw(Frame):
    def __init__(self, parent, manager, logic, account):
        super().__init__(parent)

        self.grid_columnconfigure((0, 2), weight=1)
        self.grid_columnconfigure(1, weight=2)

        self.manager = manager
        self.logic = logic

        self.account_id=account[0]
        self.account_number=account[1]

        self.back_btn = BackBtn(self,command=self.back_btn_clicked)
        self.back_btn.grid(row=0,column=0,sticky='w')

        Label(self,text="Withdraw").grid(row=0,column=1,pady=10,padx=10,sticky='n')

        Label(self,text="AccountNumber",foreground="gray").grid(row=1,column=1,padx=10,pady=(10,0),sticky='w')
        self.account_number_entry = Entry(self, bootstyle="primary")
        self.account_number_entry.grid(row=2, column=1,pady=10,padx=10, sticky='we')
        self.account_number_entry.insert(1, self.account_number)
        self.account_number_entry.configure(state='readonly')

        self.amount = Amount(self)
        self.amount.grid(row=3, column=1, pady=10,padx=10,sticky='we')

        self.withdraw_type_options = ["Cash","Transfer"]
        self.withdraw_type = Combobox(self, bootstyle="primary",state="readonly",values=self.withdraw_type_options)
        self.withdraw_type.grid(row=4, column=1, pady=10,padx=10, sticky='we')
        self.withdraw_type.current(0)

        self.destination_account_number = Entry(self, bootstyle="primary")


        self.submit = Button(self, text="Submit", bootstyle="success", command=self.logic_response)
        self.submit.grid(row=7, column=1, pady=10,padx=10, sticky='e')


        self.withdraw_type.bind("<<ComboboxSelected>>",self.specify_withdraw_type)


    def get_destination_account_number(self):
        if self.withdraw_type.get() == "Cash":
            return None
        elif self.withdraw_type.get() == "Transfer":
            destination_account_number = self.destination_account_number.get()
            if destination_account_number.strip() == "":
                print("OIN STRIP")
                return 0
            return destination_account_number
        else:
            return None

    def get_values(self):
        amount = float(self.amount.get())
        transaction_type = TransactionType.Withdraw.value
        destination_account_number = self.get_destination_account_number()
        transaction  = TransactionDTO(amount=amount, transaction_type=transaction_type,transaction_insert_date=None,
                                      account_number=self.account_number,
                                      account_id=self.account_id,
                                      destination_account_number=destination_account_number)
        return self.logic.add_transaction(transaction)

    def specify_withdraw_type(self,e=None):
        if self.withdraw_type.get() == "Transfer":
            self.label = Label(self,text="Destination Account",foreground="gray")
            self.label.grid(row=5,pady=5, column=1,padx=10, sticky='w')
            self.destination_account_number.grid(row=6, column=1, pady=(0,10),padx=10, sticky='we')
        else:
            self.destination_account_number.grid_forget()
            self.label.grid_forget()

    def logic_response(self):
        result = self.get_values()
        if not result.success:
            Messagebox.show_error(title="Error",message=result.message)
        else:
            Messagebox.show_info(title="Transaction successful",message=result.message)
            self.manager.transaction_frame()
            self.destroy()

    def back_btn_clicked(self):
        self.manager.ask_transaction_type_frame()
        self.destroy()