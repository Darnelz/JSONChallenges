## Challenge 1:

### SelectAUserForTransactions


What is it?

Json transaction data that computes the total balance/deposited/withdrawn and total transaction count.

What does it do?

- Loads Json Data

- Calculates all transactional data

- Takes in customer data (Name and customer ID)

- Replays transactions and calculates it back to JSON


How to run it?

You will be provided the text "Enter customer ID:" which you would then type down the ID of the chosen customer. The result would showcase the details of their payment history.


### Example of output:
```
Enter customer ID: 101
{
    "customer_id": 101,
    "name": "James",
    "balance": 1200,
    "total_deposited": 350,
    "total_withdrawed": 100,
    "transaction_count": 3
}

```


## Challenge 2:

### Transactionschallenge


What is it?

Just like Challenge one but computes all transactions from all account also adding Total successful/rejected transfers and duplicates across all accounts.

What does it do?

- Reads all transactional data

- Calculates all transactional data

- Displays the individual data from all account including a total conclusion




### Example of output:
```
Account_ID:  Daniel
Customer:  801
Balance:  1200
Total Deposits:  2
Total Withdraws:  0
Successful Transfers Sent:  1
Successful Transfers Recieved:  0
rejection:  0

Account_ID:  Chloe
Customer:  802
Balance:  650
Total Deposits:  1
Total Withdraws:  1
Successful Transfers Sent:  1
Successful Transfers Recieved:  0
rejection:  0

Account_ID:  Ryan
Customer:  803
Balance:  250
Total Deposits:  0
Total Withdraws:  0
Successful Transfers Sent:  1
Successful Transfers Recieved:  0
rejection:  1

Account_ID:  Emily
Customer:  804
Balance:  1650
Total Deposits:  1
Total Withdraws:  1
Successful Transfers Sent:  0
Successful Transfers Recieved:  0
rejection:  0

Total successful transfers 9
Total rejected transfers: 1
Number of duplicate transactions 1
```



