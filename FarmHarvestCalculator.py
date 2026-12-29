"""

1) Add the activity details.

a) Mention the activity name as "Farm Harvest Calculator".

b) Introduce the program as a harvest and earnings calculator.

2) Store harvest values.

a) Use the assignment operator `=` to store harvest from five fields.

b) Store each field's harvest in separate variables.

3) Use arithmetic operators.

a) Use `+` to calculate the total harvest.

b) Use `/` to calculate the average harvest per field.

c) Use `*` to calculate total earnings.

4) Display total, average, and earnings.

a) Print the total harvest in kilograms.

b) Print the average harvest per field.

c) Print the total earnings in rupees.

5) Use floor division and modulus.

a) Use `//` to calculate the number of full 25 kg bags.

b) Use `%` to calculate the leftover grain.

c) Print the full bags and leftover amount.

6) Use comparison operators.

a) Compare this year's harvest with last year's harvest.

b) Use `>` to check if this year is better.

c) Use `==` to check if both years are the same.

d) Use `>=` to check if this year is at least as good.

7) Use assignment operators.

a) Use `+=` to add bonus crop to the total.

b) Use `-=` to subtract grain saved as seeds.

c) Print the updated harvest after each change.

8) Calculate the final bag count.

a) Use floor division again after adjustments.

b) Print the final number of bags packed.

"""
field1=67
field2=61
field3=37
field4=77
field5=2022
total = field1 + field2 + field3 + field4 + field5
average = total/ 5 
print("total",total)
print("average",average)
price_per_kg=15
earning=total*price_per_kg
print("total earning",earning)
bags=total//25
leftover=total%25
print("total bags",bags)
print("leftover",leftover)
last_year=500
print("better than last year",total>last_year)
print("same as last year",total==last_year)
print("at least as good",total>=last_year)
total+=30
print("after bonas total is",total)
total-=15
print("after seed reserve total is",total)
bags=total//25
print("final bags counter",bags)