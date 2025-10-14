import numpy as np;

# CHECK HOW IT WOULD WORK
# Test: rate: 6%, Amount : 30 000, duration: 5 years


### Preleminary variable input:

## Rate input
print("What interest rate do you want? (in %)")
rate_string = input()
rate = int(rate_string)
rate = rate/100 # Changed into a decimal

## Amount input
print("What is the amount that you want to loan?")
amount_string = input()
amount = int(amount_string)


## Repayement length duration input
print("Over how many years do you want to repay it?")
duration_string = input()
duration = int(duration_string)
payements = duration*12

## First calculs to determine the total reimburshemment

J = rate/12
monthly_payement = J/(1-(1+J)**(-payements))*amount
#print(monthly_payement)

# 1st t
total = monthly_payement*payements
#print(total)



# Preleminary amount as a starting point:
temp_amount = amount * (1+rate)**duration
#print(temp_amount)



# 2 calculs: 1 with the standard 5% error margin (standard in science)
# Second with a more precise 1% error margin


### Variables
eps_1 = 0.01*amount
eps_5 = 0.05*amount
diff = total - temp_amount
i = 0


# Printing new variables
print("diff: ", end = "")
print(diff)
print("eps5 :", end = " ")
print(eps_5)
print("")

while abs(diff) > abs(eps_5) :  # normally abs(eps_5) == eps_5 due to amount being positive
    i += 1
    # Estimate a new monthly payement
    temp_amount = temp_amount * (1 + np.sign(diff) * 0.20)



    print("Attempt", end = " ")
    print(i)
    diff = total - temp_amount
    print(diff)
    print("Error : ", end = "")
    print( abs(diff)/total*100, end = "%")
    print("")



# Now that a good approximation of the total is found, we need to give the montly payement:

approx_monthly = temp_amount/payements
print("Montly payement (within 5%) : ", end = "")
print(approx_monthly)


#Now approximate within 1%