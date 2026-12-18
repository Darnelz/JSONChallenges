accounts = [
    {"account_id": 801, "customer": "Daniel", "balance": 1200},
    {"account_id": 802, "customer": "Chloe", "balance": 600},
    {"account_id": 803, "customer": "Ryan", "balance": 300},
    {"account_id": 804, "customer": "Emily", "balance": 1500}
]

transactions = [
    {"transaction_id": 1, "type": "deposit", "account_id": 801, "amount": 300},
    {"transaction_id": 2, "type": "withdrawal", "account_id": 802, "amount": 200},
    {"transaction_id": 3, "type": "transfer", "account_id": 801, "target_account": 803, "amount": 400},
    {"transaction_id": 4, "type": "withdrawal", "account_id": 803, "amount": 500},
    {"transaction_id": 5, "type": "deposit", "account_id": 804, "amount": 250},
    {"transaction_id": 6, "type": "transfer", "account_id": 802, "target_account": 804, "amount": 150},
    {"transaction_id": 6, "type": "deposit", "account_id": 801, "amount": 100},
    {"transaction_id": 7, "type": "transfer", "account_id": 803, "target_account": 999, "amount": 50},
    {"transaction_id": 8, "type": "withdrawal", "account_id": 804, "amount": -100},
    {"transaction_id": 9, "type": "deposit", "account_id": 802, "amount": 0}
]


print(transactions[2]['target_account'])


def user():

    total_rejection = 0
    total_transactions = 0

    for account in accounts:




        rejection = 0
        total_deposits = 0
        total_withdrawals = 0
        sent_transactions = 0
        recieved_transaction = 0


        for transaction in transactions:

            if account['account_id'] == transaction['account_id']:



                    # Transfer to another account

                    if transaction['type'] == 'transfer':

                        # Targeted transactions
                        if transaction['target_account'] == account['account_id']:
                            account['balance'] = account['balance'] + transaction['amount']
                            recieved_transaction = recieved_transaction + 1
                            total_transactions = total_transactions + 1


                                # Transfer to another account
                        elif account['balance'] >= transaction['amount']:
                            account['balance'] = account['balance'] - transaction['amount']
                            sent_transactions = sent_transactions + 1
                            total_transactions = total_transactions +  1


                    # Deposit

                    elif transaction['type'] == 'deposit':

                        account['balance'] = account['balance'] + transaction['amount']
                        total_deposits = total_deposits + 1
                        total_transactions = total_transactions + 1


                    # Withdraws

                    elif transaction['type'] == 'withdrawal' and account['balance'] >= transaction['amount']:

                        account['balance'] = account['balance'] + transaction['amount']
                        total_withdrawals = total_withdrawals + 1
                        total_transactions = total_transactions + 1



                    else:
                      rejection += 1
                      total_rejection = total_rejection + rejection



        print("Account_ID: ",account['customer'])
        print("Customer: ", account['account_id'])
        print("Balance: ", account['balance'])
        print("Total Deposits: ", total_deposits)
        print("Total Withdraws: ", total_withdrawals)
        print("Successful Transfers Sent: ", sent_transactions)
        print("Successful Transfers Recieved: ", recieved_transaction)
        print("rejection: ", rejection)

        print()


    print("Total successful transfers", total_transactions)
    print("Total rejected transfers:", total_rejection)

user()










def duplicate():
    list = []
    duplicatee = 0


    for transaction in transactions:


        for listing in list:

            if transaction['transaction_id'] == listing:

                duplicatee += 1


        list.append(transaction['transaction_id'])

    print("Number of duplicate transactions", duplicatee)

duplicate()











