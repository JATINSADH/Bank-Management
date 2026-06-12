import json
import random
import string
from pathlib import Path
import os

class Bank:
    database = 'data.json'
    data = []

    try:
        if Path(database).exists():
            with open(database) as fs:
                data = json.loads(fs.read())
        else:
            print('No Such File Exists')
    except Exception as err:
        print('An Exception occurred as {}'.format(err))


    @classmethod
    def __update(cls):
        with open(cls.database, 'w') as fs:
            fs.write(json.dumps(Bank.data,indent=4))
        
    @classmethod
    def __account_generate(cls):
        alpha = random.choices(string.ascii_letters, k = 3)
        num = random.choices(string.digits, k = 3)
        spchar = random.choices("!@#$%^&*", k = 1)
        id = alpha + num + spchar
        random.shuffle(id)
        return ''.join(id)

    def create_account(self):

        info = {
            'name': input('tell your name :- '),
            'age': int(input('tell your age :- ')),
            'email': input('tell your email :- '),
            'pin': int(input('tell your 4 number pin :- ')),
            'accountNo.': Bank.__account_generate(),
            'balance': 0
        }

        if info['age'] < 18 or len(str(info['pin'])) != 4:
            print('You cannot creat for your account')
        else:
            print('account has been created successfully!')
            for i in info:
                print('{} : {}'.format(i, info[i]))
            print('please note down your account number')

            Bank.data.append(info)
            Bank.__update()

    def deposite_money(self):
        acc_number = input('please tell your account number :- ')
        pin = int(input('please tell me your pin :- '))

        userdata = [i for i in Bank.data if i['accountNo.'] == acc_number and i['pin'] == pin]

        if not userdata:
            print('sorry No data found')
        else:
            amount = int(input('hoe much you want to deposit'))
            if amount > 10000 or amount < 0:
                print('sorry the amount is too much you can deposit below 10000 and above 0.')

            else:
                userdata[0]['balance'] += amount
                Bank.__update()
                print('amount deposit succesfully!')

    def withdraw_money(self):
        acc_number = input('please tell your account number :- ')
        pin = int(input('please tell me your pin :- '))

        userdata = [i for i in Bank.data if i['accountNo.'] == acc_number and i['pin'] == pin]

        if not userdata:
            print('sorry No data found')
        else:
            amount = int(input('hoe much you want to withdraw :- '))
            if userdata[0]['balance'] < amount or amount < 0:
                print('sory you dont have that much money')

            else:
                userdata[0]['balance'] -= amount
                Bank.__update()
                print('amount withdraw succesfully!')

    def show_details(self):
        acc_number = input('please tell your account number :- ')
        pin = int(input('please tell me your pin :- '))

        userdata = [i for i in Bank.data if i['accountNo.'] == acc_number and i['pin'] == pin]
        
        print('************Your information are************* \n')
        for i in userdata[0]:
            print('{} : {}'.format(i,userdata[0][i]))

    def update_details(self):
        acc_number = input('please tell your account number :- ')
        pin = int(input('please tell me your pin :- '))

        userdata = [i for i in Bank.data if i['accountNo.'] == acc_number and i['pin'] == pin]
        
        if not userdata:
            print('no such user found')
        else:
            print('you cannot change the age, account number, balance.')

            print('fill the details for change or leave it empty if no change.')

            new_data = {
                'name': input('please tell new name or press enter'),
                'email': input('please tell new email or press enter'),
                'pin': input('please tell new pin or press enter')
            }

            if new_data['name'] == "":
                new_data['name'] = userdata[0]['name']
            if new_data['email'] == "":
                new_data['email'] = userdata[0]['email']
            if new_data['pin'] == "":
                new_data['pin'] = userdata[0]['pin']

            new_data['age'] = userdata[0]['age']
            new_data['accountNo.'] = userdata[0]['accountNo.']
            new_data['balance'] = userdata[0]['balance']

            if isinstance(new_data['pin'],str):
                new_data['pin'] = int(new_data['pin'])
            
            for i in new_data:
                if new_data[i] == userdata[0][i]:
                    continue
                else:
                    userdata[0][i] = new_data[i]

            Bank.__update()
            print('detail updated succesfull!!')
    
    def delete(self):
        acc_number = input('please tell your account number :- ')
        pin = int(input('please tell me your pin :- '))

        userdata = [i for i in Bank.data if i['accountNo.'] == acc_number and i['pin'] == pin]
        
        if not userdata:
            print('sorry no such data exists')
        else:
            check = input('press Y if you actually want to delete else N')
            if check == 'n' or check == "N":
                print('bypassed')
            else:
                index = Bank.data.index(userdata[0])
                Bank.data.pop(index)
                print('Account deleted successfully!!')
                Bank.__update()



user = Bank()
print('Press 1 for creating an account')
print('Press 2 for deposite Money in the bank')
print('Press 3 for withdrawing the money')
print('Press 4 for details')
print('Press 5 for updating the details')
print('Press 6 for delete your account')

check = int(input('tell your response:-'))

if check == 1:
    user.create_account()
elif check == 2:
    user.deposite_money()
elif check == 3:
    user.withdraw_money()
elif check == 4:
    user.show_details()
elif check == 5:
    user.update_details()
elif check == 6:
    user.delete()




