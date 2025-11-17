current_age= int(input("Enter your current age : "))

def lifeInWeeks(cAge):
    years_left= 90 - cAge
    weeks_left= round((years_left * 365) / 7,2)
    print(f"You have {weeks_left} weeks left.")

lifeInWeeks(current_age)