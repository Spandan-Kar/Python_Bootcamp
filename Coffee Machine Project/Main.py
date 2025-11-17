from MenuItems import Menu, MenuItem
from CoffeeMaker import CoffeeMaker
from MoneyMachine import MoneyMachine

cm= CoffeeMaker()
menu= Menu()
mm= MoneyMachine()

print('''         (
                          )     (
                   ___...(-------)-....___
               .-""       )    (          ""-.
         .-'``'|-._             )         _.-|
        /  .--.|   `""---...........---""`   |
       /  /    |                             |
       |  |    |                             |
        \  \   |                             |
         `\ `\ |                             |
           `\ `|                             |
           _/ /\                             /
          (__/  \                           /
       _..---""` \                         /`""---.._
    .-'           \                       /          '-.
   :               `-.__             __.-'              :
   :                  ) ""---...---"" (                 :
    '._               `"--...___...--"`              _.'
  jgs ""--..__                              __..--""/
       '._     """----.....______.....----"""     _.'
          `""--..,,_____            _____,,..--""`
                        `"""----"""`
                        ''')

print('''                                                        
                         ad88    ad88                       
                        d8"     d8"                         
                        88      88                          
 ,adPPYba,  ,adPPYba, MM88MMM MM88MMM ,adPPYba,  ,adPPYba,  
a8"     "" a8"     "8a  88      88   a8P_____88 a8P_____88  
8b         8b       d8  88      88   8PP""""""" 8PP"""""""  
"8a,   ,aa "8a,   ,a8"  88      88   "8b,   ,aa "8b,   ,aa  
 `"Ybbd8"'  `"YbbdP"'   88      88    `"Ybbd8"'  `"Ybbd8"'  
                                                            
                                                            ''')

print('''                            888     d8b                         
                             888     Y8P                         
                             888                                 
88888b.d88b.  8888b.  .d8888b88888b.  88  888888b.  .d88b. .d8888b  
888 "888 "88b    "88bd88P"   888 "88b 88  8888 "88bd8P  Y8b88K      
888  888  888.d888888888     888  888 88  8888  88888888888"Y8888b. 
888  888  888888  888Y88b.   888  888 88  8888  888Y8b.         X88 
888  888  888"Y888888 "Y8888P888  888 88  8888  888 "Y8888  88888P' 
                                                                 ''')

is_on= True

while is_on:
    choice= input(f"What would you like? ({menu.get_items()}): ").lower()
    if choice == "off":
        is_on= False
    elif choice == "report":
        cm.report()
        mm.report()
    else:
        drink= menu.find_drink(choice)
        if cm.is_resource_sufficient(drink) and mm.make_payment(drink.cost):
            cm.make_coffee(drink)