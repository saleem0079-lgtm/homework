def calculate_due(bill_amount, paid_amount):
    if paid_amount < bill_amount:
        due = bill_amount - paid_amount
        print("Amount Due:", due)
    elif paid_amount == bill_amount:
        print("No Due. Payment completed.")
    else:
        extra = paid_amount - bill_amount
        print("Extra Paid", extra) 
bill = float(input("Enter Bill Amount:"))
paid= float(input("Enter Paid Amount:"))
calculate_due(bill,paid)