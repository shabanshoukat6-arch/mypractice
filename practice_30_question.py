# 1.#Write a Python program to print the following pattern:
#1
#1 2
#1 2 3
#1 2 3 4
#1 2 3 4 5
for i in range(1,11):

    for j in range(1,i+1):


        print(j,end= " ")

    print()


#2.
texts = "PytTG78t346hon"
count_upper = 0
count_lower = 0
count_digit = 0
for i in texts:
    if i.isupper():
        count_lower +=1
    
    elif i.islower():
    
        count_upper = count_upper + 1
    else:

        count_digit += 1

print(f"The uppercase letter are{count_upper}")
print(f"The lower case letters are {count_lower}")
print(f"The digits counts are {count_digit}")


# 3. 
text = "My name is Shaban Shoukat  .  ."
emp = " "
for i in text:
    if i != " ":
        emp += i
print(emp)


#4. 
name = "shaban"
em = ""
for i in name:
     em = i + em
print(em) 

#5.#  vowel

text = "Hello World"

for i in text:

    if i in "AEIOUaeiou" :

        print(i)



# 6.  Palindrome Check
name = input("Enter a name: ")

new_string = ""

for i in name:

    new_string = i + new_string

if name == new_string:


    print("Palindrome")

else:

    print("Not palindrome")


#7.  Longest Word Find

sentence = "I love Python programming".split()

longest_word = ""

for i in sentence:

    if len(i) > len(longest_word):
        longest_word = i
print(longest_word)

#8. facgtorial of a number
n = int(input("enter a number : "))
fact = 1

for i in range(1,n+1):

    fact= fact * i

print(fact) 


#9. find highest and lowest digit

lst = [12,23,34,54,231,23]

num = lst[0]

for i in lst:
    if i  > num:
        num = i
print("NOw largest number is ",num)

#10.  sum and avg of total list

lists = [1,2,3,4,5,6,7,8,9,10,23,34,56,78,99]

sum = 0

for i in lists:

    sum = sum + i

avg = sum/len(lists)

print(sum,avg)


# 11

languages = "MY name is Muhammad Shaban Shoukat"
lower_case = 0

for i in languages:

    if i.islower():

        lower_case += 1

print(lower_case)

# Q12: Character frequency count
name = "Pakistan"

count = 0

for i in name:

    if i == "a":

        count = count + 1

print(count)

# Q13: Har character ki frequency

name = "banana"

frequency = {}

for i in name:

    if i in frequency:

        frequency[i] +=  1
    else:
        frequency[i] = 1

print(frequency)

# 14 character count

my_name = input("Enter your name please: ")
count = 0

for i in my_name:
    if i == "a":
        count += 1

print(count)

#15.  result

def marks(obtained, total):

    percentage = (obtained/ total) * 100

    print(f"Your {percentage}% is ")

marks(89,100)

def sum_numbers(*numbers):


    total = 0

    for num in numbers:

        total = total + num

    return total

x = sum_numbers(10,23,234,2,12,12)

print(x)

#===================================== Question 21  – Bank Account ================================================================


class BankAccount:
    def __init__(self,Account_holder,Balance):
        self.Account_holder = Account_holder  #public variable
        self.__Balance = Balance              #private variable
    

    def deposit(self,amount):

        if amount > 0:

            self.__Balance += amount

            print(f"Amount has been deposited into your account{self.__Balance}")

        else:

            print("Invalid Amount")
    
    def withdraw(self,amount):

        if amount > 0 and amount<= self.__Balance:

            self.__Balance -= amount

            print(f"Amount has been deducted from your account {self.__Balance}")

        else:

            print("Insufficient Balance")

    def get_balance(self):

        return self.__Balance
    
Bank = BankAccount("Shaban",50000)

Bank.deposit(120)

Bank.withdraw(100)

print(Bank.get_balance())



# ======================== Question 22   Online Shopping Wallet====================================================================

class OnlineShoppingWallet:

    def __init__(self,username,wallet_balance):

        self.username = username

        self.__wallet_balance = wallet_balance
    
    def add_money(self,amount):

        if amount > 0:

            self.__wallet_balance += amount

            print("Amount has been increase into your wallet balance")
    def spend_money(self,amount):

        if amount > 0 and amount <= self.__wallet_balance:
             
             self.__wallet_balance -= amount

        else:

            print("Not enough balance")

    def check_balance(self):


        return self.__wallet_balance
    
online = OnlineShoppingWallet("Shaban",1200000)

online.add_money(10000)

online.spend_money(9999)

print(online.check_balance())


# ============================================ Question 23 – Employee Payroll System ===================================================


class Employee_Payroll_system:

    def __init__(self,employee_name,employee_id,salary,bonus):

        self.employee_name = employee_name

        self.employee_id = employee_id

        self.__salary = salary

        self.__bonus = bonus 
    
    def get_salary(self):

        return self.__salary
    
    def set_salary(self,new_salary):

        if new_salary >= 0 and new_salary != 0:

            self.__salary = new_salary

        else:

            print("Invalid salary")

    def add_bonus(self,amount):

        if amount > 0 :

            self.__bonus += amount

            print("Congratulations! You got bonus. ")
        else:

            print("Invalid Bonus")

    def calculate_total_salary(self):

        Total_salary = self.__bonus + self.__salary

        return Total_salary

employee = Employee_Payroll_system("Shaban",1202,15000,0)

print(employee.get_salary())

employee.set_salary(2500)

employee.add_bonus(2500)

print(employee.calculate_total_salary())


# =============================================== Question 24  – Digital Wallet System ======================================

class Digital_Wallet_System:

    def __init__(self,username,balance,pin):

        self.username = username

        self.__balance = balance

        self.__pin = pin

    def verify_pin(self,pin):

        return self.__pin == pin

    def deposit(self,amount):

        if amount > 0:

            self.__balance += amount

        else:
            print("Invalid amount")

    def withdraw(self,amount,pin):

        if self.__pin == pin:

            print("Login Successfully! ")

            if amount<= self.__balance:

                self.__balance -= amount

            else:

                print("Insufficient Balance")

        else:

            print("You entered a wrong pin")

    def get_balance(self,pin):

        if self.__pin == pin:

            return self.__balance
        else:
            print("Wrong PIN")
        
digital = Digital_Wallet_System("Shaban",25000,4321)

print(digital.verify_pin(4321))

digital.deposit(1000)

digital.withdraw(500,4321)

print(digital.get_balance(4321))

# ==================================== Question 25 – Hospital Patient Record System ===========================================

class HospitalRecordSystem:
    def __init__(self,patient_name,patient_id,age,disease,bill):

        self.patient_name = patient_name

        self.patient_id = patient_id

        self.__age = age

        self.__disease = disease

        self.__bill = bill

    def get_patient_info(self):

        return self.patient_name,self.patient_id
    
    def update_bill(self,amount):
         
         if amount > 0 :
             
             self.__bill += amount
             
             print(f"Bill has been update {self.__bill}")

         else:
             
             print("Invalid bill")

    def pay_bill(self,amount):

        if amount > 0 and amount <=self.__bill:

            self.__bill -= amount

            print("Bill has been paid")

            print(f"now total bill is {self.__bill}")

        else:

            print("invalid amount")

    def change_disease(self,new_disease):

        self.__disease = new_disease

        print("Diseases update successfully! ")

        return self.__disease
    
hospital = HospitalRecordSystem("ali",1204,19,"Maleria",0)

print(hospital.get_patient_info())

hospital.update_bill(5000)

hospital.pay_bill(3000)

print(hospital.change_disease("Dengue"))



# ================================================== Question 26(Inheritence) — University Management System ==============================================
class Person:

    def __init__(self,name,age,gender,phone):

        self.name = name 

        self.age = age 

        self.gender = gender 

        self.phone = phone

    def introduce(self):

        print(f"The name of person is {self.name}. ")

        print(f"The age of {self.name} is {self.age}. ")

        print(f"The gender of {self.name} is {self.gender}. ")

        print(f"The phone of {self.name} is {self.phone}. ")
    
class Student(Person):

    def __init__(self, name, age, gender, phone,roll_no,semester,cgpa,department):

        super().__init__(name, age, gender, phone)

        self.roll_no = roll_no

        self.semester = semester

        self.cgpa = cgpa

        self.department = department

    def study(self):

        print(f"The name of student {self.name} and age is {self.age} years old. ")

        print(f"The name of student {self.name} and his semester is {self.semester} in {self.department}. ")

        print(f"The name of student {self.name}   and his cgpa {self.cgpa}. ")

        print(f"The name of student {self.name} and his department is  {self.department} in IUB. ")

class Teacher(Person):

    def __init__(self, name, age, gender, phone,teacher_id,subject,salary,experience):

        super().__init__(name, age, gender, phone)

        self.teacher_id = teacher_id

        self.subject = subject

        self.salary = salary 

        self.experience = experience

    def teach(self):

        print(f"The name of teacher is {self.name} and teaching ID is {self.teacher_id}. ")

        print(f"The name of teacher is {self.name} and her subject is {self.subject}. ")

        print(f"The name of teacher is {self.name} and her salary is {self.salary}. ")

        print(f"The name of teacher is {self.name} and her teaching experience is {self.experience} years. ")

class universty:

    def __init__(self,uni_name,city,ranking,total_student):

        self.uni_name = uni_name

        self.city = city

        self.ranking = ranking
        
        self.total_student = total_student
    
    def show_details(self):

        print(f"The name of universty is {self.uni_name}. " )

        print(f"The name of universty is {self.uni_name} and his city is {self.city}. ")

        print(f"The name of universty is {self.uni_name} and his ranking in world is {self.ranking}. ")

        print(f"The name of universty is {self.uni_name} and total students  is {self.total_student}. ")


p1 = Person("Shaban",19,"Male","0300- 78397442")

p1.introduce()

s1 = Student("Ali",20,"Male","0303-1899482",1202,"3rd",3.75,"Computer Science")

s1.study()

t1 = Teacher("Sir Imran Sarwar Bajwa Sahab",50,"Male","0308-8423221",104822,"Object Oriented Programming",200000,"20 years")

t1.teach()

u1 = universty("Islamia Universty Bahawalpur","Bahawalpur","Lowest",80000)

u1.show_details()


# bubble sort
arr = [5, 2, 8, 1, 3]

n = len(arr)

for i in range(n - 1):
    for j in range(n - i - 1):
        if arr[j] > arr[j + 1]:
            arr[j], arr[j + 1] = arr[j + 1], arr[j]

print("Sorted array:", arr)

# binary search

arr = [1, 2, 3, 5, 8, 10, 15]

target = 8

left = 0
right = len(arr) - 1

while left <= right:
    mid = (left + right) // 2

    if arr[mid] == target:
        print("Element found at index:", mid)
        break

    elif arr[mid] < target:
        left = mid + 1

    else:
        right = mid - 1

else:
    print("Element not found")


# Q16.  Prime number check

num = int(input("Enter a number: "))

is_prime = True

if num < 2:
    is_prime = False

for i in range(2,num):

    if num % i == 0:

        is_prime = False

        break

if is_prime:
    print(f"{num} is a prime number")
else:
    print(f"{num} is not a prime number")


# Q17.  Fibonacci series

terms = 10

a = 0
b = 1

for i in range(terms):

    print(a,end=" ")

    a , b = b , a+b

print()


# Q18.  GCD of two numbers

x = 36
y = 60

gcd = 1

for i in range(1, min(x,y) + 1):

    if x % i == 0 and y % i == 0:

        gcd = i

print(f"The GCD of {x} and {y} is {gcd}")


# Q19.  Remove duplicates from a list (without using set())

my_list = [1,2,2,3,4,4,5,6,6,6,7]

unique_list = []

for i in my_list:

    if i not in unique_list:

        unique_list.append(i)

print("List after removing duplicates:", unique_list)


# Q20.  Count words in a sentence

sentence = "the quick brown fox jumps over the lazy dog the fox ran away"

words = sentence.split()

word_count = {}

for w in words:

    if w in word_count:
        word_count[w] += 1
    else:
        word_count[w] = 1

print(word_count)


# ================================= Question 27 – Library Management System ============================================


class Library:

    def __init__(self,book_name,author,total_copies):

        self.book_name = book_name

        self.author = author

        self.__total_copies = total_copies

        self.__issued_copies = 0

    def issue_book(self):

        if self.__issued_copies < self.__total_copies:

            self.__issued_copies += 1

            print(f"{self.book_name} has been issued. ")

        else:

            print("No copies available right now")

    def return_book(self):

        if self.__issued_copies > 0:

            self.__issued_copies -= 1

            print(f"{self.book_name} has been returned. ")

        else:

            print("No book was issued")

    def available_copies(self):

        return self.__total_copies - self.__issued_copies


lib = Library("Python Crash Course","Eric Matthes",3)

lib.issue_book()

lib.issue_book()

print(lib.available_copies())

lib.return_book()

print(lib.available_copies())


# linear search

arr = [4, 9, 1, 7, 15, 3]

target = 7

found_index = -1

for i in range(len(arr)):

    if arr[i] == target:

        found_index = i

        break

if found_index != -1:
    print("Element found at index:", found_index)
else:
    print("Element not found")
