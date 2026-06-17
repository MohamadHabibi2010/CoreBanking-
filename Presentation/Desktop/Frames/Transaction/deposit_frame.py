from ttkbootstrap import Frame ,Button,Label,Entry
from Presentation.Desktop.UiComponents.amount import Amount
from Common.enums.transaction_type import TransactionType
from Common.DTO.transaction_dto import TransactionDTO
from Presentation.Desktop.UiComponents.back_btn import BackBtn
from ttkbootstrap.dialogs import Messagebox


class Deposit(Frame):
    def __init__(self, parent, manager,logic,account):
        super().__init__(parent)

        self.grid_columnconfigure((0,2), weight=1)
        self.grid_columnconfigure(1,weight=2)

        self.logic = logic
        self.account_id = account[0]
        self.account_number = account[1]
        self.manager = manager

        self.back_btn = BackBtn(self,command=self.back_btn_clicked)
        self.back_btn.grid(row=0,column=0,sticky='w')

        Label(self,text="Deposit").grid(row=0,column=1,pady=10,sticky='n')


        Label(self,text="AccountNumber",foreground="gray").grid(row=1,column=1,pady=(10,0),sticky='w')
        self.account_number_entry = Entry(self,bootstyle="primary")
        self.account_number_entry.grid(row=2, column=1,pady=10,padx=10, sticky='we')
        self.account_number_entry.insert(0, self.account_number)
        self.account_number_entry.configure(state='readonly')

        self.amount = Amount(self)
        self.amount.grid(row=3, column=1,pady=10,padx=10, sticky='we')

        self.submit = Button(self,text="Submit",bootstyle="success",command=self.logic_response)
        self.submit.grid(row=4, column=1,padx=10,pady=10, sticky='e')

    def get_values(self):
        amount = float(self.amount.get())
        transaction_type = TransactionType.Deposit.value
        transaction = TransactionDTO(amount=amount, transaction_type=transaction_type, transaction_insert_date=None,
                                     account_number=self.account_number,
                                     account_id=self.account_id,
                                     destination_account_number=None)

        return self.logic.add_transaction(transaction)


    def logic_response(self):
        result = self.get_values()
        if not result.success:
            Messagebox.show_error(title="Error", message=result.message)
        else:
            Messagebox.show_info(title="Transaction successful", message=result.message)
            self.manager.transaction_frame()
            self.destroy()

    def back_btn_clicked(self):
        self.manager.ask_transaction_type_frame()
        self.destroy()