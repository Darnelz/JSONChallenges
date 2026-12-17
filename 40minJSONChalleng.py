import json

raw_data = """
{
    "customers": [
        {
            "id": 101,
            "name": "James",
            "balance": 1200,
            "transactions": [
                {"transaction_id": "T001", "type": "deposit", "amount": 300},
                {"transaction_id": "T002", "type": "withdrawal", "amount": 100},
                {"transaction_id": "T003", "type": "deposit", "amount": 50}
            ]
        },
        {
            "id": 102,
            "name": "Sarah",
            "balance": 2500,
            "transactions": [
                {"transaction_id": "T004", "type": "withdrawal", "amount": 200},
                {"transaction_id": "T005", "type": "deposit", "amount": 400}
            ]
        },
        {
            "id": 103,
            "name": "David",
            "balance": 800,
            "transactions": [
                {"transaction_id": "T006", "type": "deposit", "amount": 150},
                {"transaction_id": "T007", "type": "withdrawal", "amount": 50}
            ]
        },
         {
            "id": 104,
            "name": "Bob",
            "balance": 20000,
            "transactions": [
                {"transaction_id": "T008", "type": "deposit", "amount": 0},
                {"transaction_id": "T009", "type": "withdrawal", "amount": 0},
                {"transaction_id": "T010", "type": "deposit", "amount": 0},
                {"transaction_id": "T011", "type": "deposit", "amount": 0}
            ]
        }
    ]
}
"""

data = json.loads(raw_data)



# user input later


chosen = int(input("Enter customer ID:"))


def userinput():
    store = ""
    for user in data['customers']:
        if user['id'] == chosen:
           store = user['id']

           return store

    return





def customer_summary():
    # if user typed this out
    chosen = userinput()
    #chosen = userinput()


    mainuser = {}
    for user in data['customers']:
        if user['id'] == chosen:
            mainuser['customer_id'] = user['id']
            mainuser['name'] = user['name']
            mainuser['balance'] = user['balance']


            return mainuser

    return










def deposit():

    total_deposited = 0
    count = 0
    chosen = userinput()
    mainuser = customer_summary()





    for user in data['customers']:

        if user['id'] == chosen:
            transactions = data['customers'][count]['transactions']
            if len(transactions) > 0:

                for deposit in transactions:

                     if deposit['type'] == 'deposit':

                        total_deposited = total_deposited + deposit['amount']

        count = count + 1

    mainuser["total_deposited"] = total_deposited


    return mainuser








def withdraw():

    total_withdrawed = 0
    count = 0
    chosen = userinput()
    mainuser = deposit()


    for user in data['customers']:

        if user['id'] == chosen:
            transactions = data['customers'][count]['transactions']
            if len(transactions) > 0:



                    for withdraw in transactions:





                             if withdraw['type'] == 'withdrawal':

                                total_withdrawed = total_withdrawed + withdraw['amount']




        count = count + 1
    mainuser["total_withdrawed"] = total_withdrawed


    return mainuser







def length():

    transaction_count = 0
    #if user typed this out

    chosen = userinput()
    mainuser = withdraw()

    for user in data['customers']:
        if user['id'] == chosen:

         transaction_count = (len(user['transactions']))
         mainuser["transaction_count"] =  transaction_count
         return mainuser








def final():
    id = length()

    if id == None:
        print("Out of range")
        return
    Turn = json.dumps(id, indent = 4)
    print(Turn)





final()




