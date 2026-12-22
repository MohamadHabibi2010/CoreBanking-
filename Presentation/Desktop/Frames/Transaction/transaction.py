from ttkbootstrap import Frame ,Label,Button,Treeview,Entry
from Presentation.API.Scraper.scrap_dollar_value import scraping_dollar_value
from Presentation.Desktop.UiComponents.back_btn import BackBtn
from tkinter import filedialog
from ttkbootstrap.dialogs import Messagebox
from Common.enums.account_type import AccountType

class Transaction(Frame):
    def __init__(self, parent, vm,transaction_business,account):
        super().__init__(parent)

        self.view_manager = vm
        self.transaction_business = transaction_business

        self.account_id = account[0]
        self.account_number = account[1]
        self.account_type = account[2]

        self.current_page = 1

        self.columnconfigure((1,2,3,4),weight=1)

        self.rowconfigure((0,1,2),weight=0)
        self.rowconfigure(5,weight=1)

        self.information_table = Treeview(self,selectmode="extended",columns =(
            "amount",
            "transaction_Type",
            "destination_account_number",
            "insert_datetime"))
        self.information_table.grid(row =5 ,column=1,columnspan=3,padx=20, pady=(0,10), sticky="news")
        self.information_table.heading("#0",text="NO",anchor="w")
        self.information_table.column("#0",width=60)
        self.information_table.heading("#1",text="Amount",anchor="w")
        self.information_table.heading("#2",text="Transaction Type",anchor="w")
        self.information_table.heading("#3",text="Destination Account",anchor="w")
        self.information_table.heading("#4",text="Insert DateTime ",anchor="w")

        self.account_number_label = Label(self,text="",font=("Arial",20,"bold"))
        self.account_number_label.grid(row=0,column=2,columnspan=2,padx=10,pady=10, sticky="news")

        self.balance_label = Label(self,text="",font=("Arial",20,"bold"))
        self.balance_label.grid(row=1,column=2,columnspan=2,padx=10,pady=10, sticky="news")

        self.currency_label = Label(self,text="",font=("Arial",20,"bold"))
        self.currency_label.grid(row=2,column=2,columnspan=2,padx=10,pady=10, sticky="news")

        back_btn = BackBtn(self,command=self.back_button_func)
        back_btn.grid(row=0,column=0,padx=10,pady=10,ipadx=30)

        self.search_entry = Entry(self, bootstyle="primary")
        self.search_entry.grid(row=3, column=1,columnspan=3,padx=20, pady=20, sticky="ew")

        self.search_btn = Button(self,bootstyle="info",text="Search",command=self.search_btn)
        self.search_btn.grid(row=3,column=4,padx=(0,20), pady=(0,10),sticky="ew")

        self.create_transaction_btn = Button(self, text="Create Transaction",bootstyle="success",command=self.create_transaction)
        self.create_transaction_btn.grid(row=4, column=1, padx=20, pady=(0,10), ipady =3, sticky="ew",)

        self.create_pdf_btn= Button(self, text="Create pfd",bootstyle="primary",command=self.create_pdf)
        self.create_pdf_btn.grid(row=4, column=2, padx=(0,20), pady=(0,10), ipady =3, sticky="ew")

        self.create_chart_btn = Button(self, text="Create Chart",bootstyle="info",command=self.create_chart)
        self.create_chart_btn.grid(row=4, column=3, padx=(0,20) , pady=(0,10), ipady =3, sticky="ew")

        self.refresh_table(self.get_data(self.account_id))

    def back_button_func(self):
        self.view_manager.account_management_frame()
        self.destroy()

    def get_data(self,account_id,term=None):
        response = self.transaction_business.get_transaction_list(account_id,term)
        if response.success:
            transaction_list = response.data["transaction_list"]
            return transaction_list

        else:
            Messagebox.show_error(title="Error",message=response.message)
            self.after(1,self.destroy)
            self.view_manager.account_management_frame()
            return False


    def search_btn(self):
        term  =self.search_entry.get().strip().lower()
        transaction_list = self.get_data(self.account_id,term)
        self.refresh_table(transaction_list)

    def refresh_table(self, data_list):
        self.information_table.delete(*self.information_table.get_children())
        for i,transaction in enumerate(data_list):
            self.information_table.insert("", "end", text=str(i+1),
                                          iid=transaction.id,
                                          values=(transaction.amount,
                                                  transaction.transaction_type.name,
                                                  transaction.destination_account_number,
                                                  transaction.transaction_insert_date))
        self.set_account_balance()

    def set_account_balance(self):
        result  =self.transaction_business.get_balance_by_account_id(self.account_id)
        if not result.success:
            Messagebox.show_error(title="Error",message=result.message)
            self.after(1,self.destroy)
            self.view_manager.account_management_frame()
        else:
            self.account_number_label.configure(text=f"Account Number:{self.account_number}")
            self.balance_label.configure(text=f"Balance :{result.data}$")

            if self.account_type == AccountType.Currency.name:
                dollar_valur = scraping_dollar_value()
                rial_value = dollar_valur * result.data
                self.currency_label.configure(text=f"Balance:{rial_value} Rials")

    def create_transaction(self):
        self.view_manager.ask_transaction_type_frame()

    def create_pdf(self):
        file_path =filedialog.asksaveasfilename(defaultextension=".pdf",filetypes=[("PDF","*.pdf")])
        self.transaction_business.create_transaction_pdf(self.account_id,file_path,self.account_number)

    def create_chart(self):
        self.transaction_business.create_chart(self.account_id)