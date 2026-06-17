from reportlab.lib.units import inch
from Business.Validator.TransactionsHandler.transaction_amount_handler import AccountTransactionAmountHandler
from Business.Validator.TransactionsHandler.transaction_balance_handler import AccountTransactionBalanceHandler
from Business.Validator.TransactionsHandler.account_transaction_limit_handler import AccountTransactionLimitHandler
from Business.Validator.TransactionsHandler.account_type_handler import AccountTypeHandler
from Business.Validator.base_handler import BaseHandler
from Common.DTO.transaction_dto import TransactionDTO
from Common.enums.SearchEnums.account_search_type import AccountSearchType
from Common.enums.transaction_type import TransactionType
from Business.Validator.TransactionsHandler.create_transaction_request import CreateTransactionRequest
from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, TableStyle,Image
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
import os
import matplotlib.pyplot as plt
from Common.DTO.response import Response
from _datetime import datetime ,timedelta
from matplotlib.dates import DateFormatter
import matplotlib.dates as mdates
from decimal import Decimal
from Business.Validator.TransactionsHandler.account_status_handler import AccountStatusHandler


class TransactionBusiness:
    def __init__(self,transaction_repository,account_repository):
        self.transaction_repository = transaction_repository
        self.account_repository = account_repository

    def get_transaction_list(self,account_id,term):
        try:
            transaction_list= self.transaction_repository.get_transaction_list(account_id,term)
            return Response(True,"",{
                "transaction_list" :transaction_list})
        except:
            return Response(False,"Internal error. Couldn't load data",None)

    def get_balance_by_account_id(self,account_id):
        try:
            balance = self.transaction_repository.get_balance_by_account_id(account_id)
            return Response(True,"",balance)
        except:
            return Response(False,"Internal error. Couldn't load data",None)

    def validate_transaction(self,transaction):
        account = self.account_repository.get_account(AccountSearchType.BY_ID, transaction.account_id)
        if not account:
            return Response(False,"Account not found",None)

        max_transaction_limit_for_day = 10000
        last_day_transaction_sum = self.transaction_repository.get_sum_24_hours(transaction.account_id,
                                                                                transaction.transaction_type)

        if not self.transaction_repository.check_last_transaction(transaction.account_id):
            return Response(False, 'A transaction was recently made. please wait one minute and try again', None)
        request = CreateTransactionRequest(transaction.account_number,
                                           account.is_active,
                                           account.balance,
                                           account.account_type.name,
                                           transaction.amount,
                                           transaction.transaction_type,
                                           transaction.transaction_insert_date,
                                           transaction.destination_account_number,
                                           last_day_transaction_sum,
                                           max_transaction_limit_for_day)

        base_handler = BaseHandler()
        balance_handler = AccountTransactionBalanceHandler()
        amount_handler = AccountTransactionAmountHandler()
        limit_handler = AccountTransactionLimitHandler()
        account_type_handler = AccountTypeHandler()
        account_status_handler = AccountStatusHandler()

        base_handler.set_next(amount_handler)
        amount_handler.set_next(account_type_handler)
        account_type_handler.set_next(balance_handler)
        balance_handler.set_next(limit_handler)
        limit_handler.set_next(account_status_handler)

        result = amount_handler.validate(request)
        if not result.success:
            return result

        return Response(True,"",None)

    def add_transaction(self,transaction):
        result  = self.validate_transaction(transaction)
        if result.success:
            if  transaction.destination_account_number is not None:
                destination_account_id  =self.account_repository.get_account_id_account_number(transaction.destination_account_number)
                if not destination_account_id:
                    return Response(False,"Destination Account not found",None)
                destination_transaction  = TransactionDTO(amount=transaction.amount,
                                                          transaction_type=TransactionType.Deposit.value,
                                                          transaction_insert_date=None,
                                                          account_number=str(transaction.destination_account_number),
                                                          account_id=destination_account_id,
                                                          destination_account_number=None)
                destination_result = self.validate_transaction(destination_transaction)
                if destination_result.success:
                    transaction.destination_account_number = destination_account_id
                    self.transaction_repository.create_transaction(transaction)
                    self.transaction_repository.create_transaction(destination_transaction)
                    return Response(True,"Operation successful.",None)
                else:
                    return destination_result
            else:
                self.transaction_repository.create_transaction(transaction)
                return Response(True,"Operation successful.",None)
        else:
            return result

    def create_transaction_pdf(self,account_id,file_path,account_number):
        if file_path:
            response = self.get_transaction_list(account_id,None)
            transaction_list = response.data["transaction_list"]

            elements_list =[]

            pdf_doc = SimpleDocTemplate(file_path,pagesize=A4)

            title_style = getSampleStyleSheet()
            header = Paragraph(f"Transactions PDF",title_style["Title"])
            elements_list.append(header)

            account = Paragraph(f"Account Number: {account_number}",title_style["Title"])
            elements_list.append(account)

            logo_path = r"F:\CoreBanking\Image\BankLogo.png"

            logo_width = 0.8 *inch
            logo_height = 0.8 *inch

            logo = Image(logo_path,width=logo_width,height=logo_height)
            logo.hAlign = "LEFT"
            elements_list.insert(1,logo)

            data_table = [
                ["NO","Amount","Transaction Type","Insert Date","Destination Account"]
                ]

            for i , t in enumerate(transaction_list):
                data_table.append([i + 1, t.amount, t.transaction_type.name, t.transaction_insert_date, t.destination_account_number])

            table_style = TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#4A90E2')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
                ('FONTSIZE', (0, 0), (-1, -1), 9),
                ('GRID', (0, 0), (-1, -1), 0.4, colors.grey),
                ('ROWBACKGROUNDS', (0, 1), (-1, -1),
                 [colors.HexColor('#FAFAFA'), colors.HexColor('#FFFFFF')]
                 ),
                ('LEFTPADDING', (0, 0), (-1, -1), 6),
                ('RIGHTPADDING', (0, 0), (-1, -1), 6),
                ('TOPPADDING', (0, 0), (-1, -1), 4),
                ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
            ])

            transaction_table = Table(data_table,colWidths=(60,120,120,140,140))
            elements_list.append(transaction_table)
            transaction_table.setStyle(table_style)

            pdf_doc.build(elements_list)
            os.startfile(file_path)

    def create_chart(self,account_id,initial_balance=0):

        transaction_data = self.transaction_repository.get_transaction_list(account_id,None)

        transaction_data.sort(key=lambda x: datetime.strptime(x.transaction_insert_date,"%Y-%m-%d %H:%M:%S"))
        dates_with_time = []
        balances = []
        current_balance = float(Decimal(str(initial_balance)))

        if initial_balance ==0:
            first_tx_datetime =  datetime.strptime(transaction_data[0].transaction_insert_date,"%Y-%m-%d %H:%M:%S")
            first_tx_amount = float(transaction_data[0].amount)
            dates_with_time.append(first_tx_datetime - timedelta(seconds=1))
            balances.append(first_tx_amount)

        for tx in transaction_data:
            tx_date  = datetime.strptime(tx.transaction_insert_date,"%Y-%m-%d %H:%M:%S")
            tx_amount = float(tx.amount)
            tx_type = tx.transaction_type.name

            if tx_type == "Withdraw":
                current_balance -= tx_amount
            elif tx_type == "Deposit":
                current_balance += tx_amount

            dates_with_time.append(tx_date)
            balances.append(current_balance)

        processed_dates =  []
        if dates_with_time:
            processed_dates.append(dates_with_time[0])
            for i in range(1,len(dates_with_time)):
                time_difference = dates_with_time[i] - dates_with_time[i-1]
                if time_difference.total_seconds() < 1:
                    processed_dates.append(dates_with_time[i]+timedelta(days=1))
                else:
                    processed_dates.append(dates_with_time[i])
        else:
            processed_dates =dates_with_time

        fig ,ax  = plt.subplots(figsize=(12,6))
        plt.plot(processed_dates,balances,linestyle="-",marker="o",color='mediumblue')


        date_formatter = DateFormatter("%Y-%m-%d %H:%M:%S")
        locator  =mdates.AutoDateLocator(minticks=5, maxticks=10)

        ax.xaxis.set_major_formatter(date_formatter)
        ax.xaxis.set_major_locator(locator)
        ax.set_xticks(processed_dates)

        plt.xticks(rotation=45,ha='right')

        plt.title("Transaction Data")
        plt.ylabel("Balance",fontsize=12)
        plt.xlabel("Date And Time",fontsize=12)
        plt.grid(True,alpha=0.5)
        plt.tight_layout()
        plt.show()
        return Response(True,"",None)