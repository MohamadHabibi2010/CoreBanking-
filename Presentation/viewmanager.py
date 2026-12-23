from Presentation.Desktop.Frames.home_page import HomePage
from Presentation.Desktop.Frames.my_profile import MyProfile
from Presentation.Desktop.Frames.Account.account_management import AccountManagement
from Presentation.Desktop.Frames.Transaction.transaction import Transaction
from Presentation.Desktop.Frames.register_frame import RegisterFrame
from Presentation.Desktop.Frames.login import Login
from Presentation.Desktop.Frames.Transaction.withdraw_frame import Withdraw
from Presentation.Desktop.Frames.Transaction.deposit_frame import Deposit
from Presentation.Desktop.Frames.Transaction.ask_transaction_type_frame import TransactionTypeFrame
from Presentation.Desktop.Frames.Account.create_account_frame import CreateAccountFrame
from Presentation.Desktop.Frames.employee_management import EmployeeManagement
from Presentation.Desktop.Frames.change_password import ChangePassFrame
from Presentation.Desktop.Frames.reset_password import ResetPassword

class ViewManager:
    def __init__(self,window,container):
        self.current_frame = None
        self.application_window = window
        self.container = container

        self.FRAMES = {
            "LoginFrame":lambda parent,vm :Login(parent,vm,container.login_business),
            "RegisterFrame":lambda parent,vm :RegisterFrame(parent,vm,container.register_business),
            "AccountManagementFrame":lambda parent,vm :AccountManagement(parent,vm,container.account_business,container.current_user),
            "EmployeeManagementFrame":lambda parent,vm :EmployeeManagement(parent,vm,container.employee_business,container.current_user),
            "TransactionFrame":lambda parent,vm,*args :Transaction(parent,vm,container.transaction_business,*args),
            "ProfileFrame":lambda parent,vm,*args :MyProfile(parent,vm,container.employee_business,container.current_user),
            "HomePageFrame":lambda parent,vm,*args:HomePage(parent,vm,container.current_user),
            "ChangePasswordFrame": lambda parent,vm:ChangePassFrame(parent,vm,container.employee_business,container.current_user),
            "ResetPasswordFrame": lambda parent,vm:ResetPassword(parent,vm,container.employee_business),

        }

    def set_current_user(self,user):
        self.container.current_user = user


    def show_frame(self,frame_name,*args):
        if self.current_frame :
            self.current_frame.destroy()
            self.current_frame = None
        class_frame = self.FRAMES[frame_name]

        self.current_frame = class_frame(self.application_window,self,*args)
        self.current_frame.grid(row=0,column=0,sticky='nsew')
        self.current_frame.tkraise()

    def create_child(self,parent):
        vm = ViewManager(parent,self.container)
        vm.parent = self
        return vm
