def total_current_bill(burned_units):
    if burned_units>= 0 and burned_units <= 100:
        return burned_units*5
    elif burned_units>100 and burned_units <= 200:
        eb1 = burned_units - 100
        tb1 = 100*5 + (eb1*7)
        return tb1
    elif burned_units>200 and burned_units <= 300:
        eb2 = burned_units - 200
        tb2 = (100*5) + (100*7) + (eb2 * 10)
        return tb2
    else:
        eb3 = burned_units - 300
        tb3 = (100*5) + (100*7) + (100*10) + (eb3*12)
        return tb3
burned_units = int(input("Enter burned units: "))
Total = total_current_bill(burned_units)
print(f"{Total}")
