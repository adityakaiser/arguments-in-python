def total_calc(bill_amount, tip_perc):
    # define function to calculate tip
    total = bill_amount * (1 + 0.01 * tip_perc)
    total = round(total,2)
    print(f"please pay ${total}")
total_calc(2395,94)    

print(round(45.54321,2))
