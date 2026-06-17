from Common.enums.transaction_type import TransactionType
from Common.repository.ITransactionRepository import ITransactionRepository
import pyodbc
from Common.Entities.transaction import Transaction
from Common.enums.bank_account_status import BackAccountStatus
from Common.DTO.response import Response


class TransactionRepository(ITransactionRepository):
    def __init__(self,db_name,sever):
        self.server = sever
        self.database = db_name

    def connect(self):
        connection_string = (
            "Driver={SQL Server};"
            f"Server={self.server};"
            f"Database={self.database};"
            f"Trusted_Connection=yes;"
        )
        return pyodbc.connect(connection_string)

    def get_transaction_list(self,account_id,term):
        transaction_list= []
        type_mapping = {
            "deposit": 1,
            "withdraw": 2,
        }

        with self.connect() as conn:
            cursor = conn.cursor()
            query = """
                    SELECT [Transaction].ID
                          ,Amount
                          ,[TransactionTypeID]
                          ,InsertDateTime
                          ,AccountNumber
                    FROM [Transaction]
                    Left Join Account
                         ON [Transaction].DestinationAccount = Account.ID
                    WHERE 
                        [Transaction].AccountID = ?     
                    
                    """
            params = [account_id]
            if term:
                if isinstance(term,str):
                    term  = term.lower()
                mapped_type = type_mapping.get(term)

                query += """ AND (
                Amount LIKE ? OR
                InsertDateTime LIKE ? OR
                AccountNumber LIKE ? OR
                DestinationAccount LIKE ? OR
                [TransactionTypeID] LIKE ? ) """
                search_term_like = f"%{term}%"
                params.extend([search_term_like, search_term_like,
                               search_term_like, search_term_like,
                               mapped_type if mapped_type else term])

            query += """
            ORDER BY [Transaction].ID DESC """

            cursor.execute(query,tuple(params))
            data  = cursor.fetchall()
            for row in data:
                transaction= Transaction(*row)
                transaction_list.append(transaction)
        return transaction_list


    def get_balance_by_account_id(self,account_id):
        with self.connect() as conn:
            cursor = conn.cursor()
            cursor.execute(""" 
            Select ISNULL(SUM(IIF(TransactionTypeID=1,Amount,-Amount)),0) as balance
            From [Transaction]
            Where [Transaction].AccountID = ? """,(account_id,))
            data = cursor.fetchone()
            if data :
                return data[0]
            else:
                return None


    def get_sum_24_hours(self,account_id,transaction_type_id):
        with self.connect() as conn:
            cursor = conn.cursor()
            cursor.execute("""
            SELECT SUM(Amount) 
            FROM [Transaction] 
            WHERE AccountID = ?
                AND TransactionTypeID  =?
                AND InsertDateTime >= DATEADD(day , -1,GETDATE())  """,(account_id,transaction_type_id))
            result = cursor.fetchone()[0]
            if not result:
                return 0
            return result

    def check_last_transaction(self,account_id):
        with self.connect() as conn:
            cursor = conn.cursor()
            cursor.execute("""
            SELECT COUNT(*) 
            FROM [Transaction] 
            WHERE AccountID = ?
                AND InsertDateTime >= DATEADD(minute,-1,GETDATE())""",(account_id,))
            result = cursor.fetchone()[0]
            return result == 0

    def create_transaction(self, transaction):
        with self.connect() as conn:
            cursor = conn.cursor()
            cursor.execute("""
             INSERT INTO [Transaction] (
             Amount,
             TransactionTypeID,
             AccountID,
             DestinationAccount)
             VALUES (?,?,?,?)""",(transaction.amount,transaction.transaction_type,transaction.account_id,transaction.destination_account_number))
            conn.commit()
            return Response(True,"",None)
