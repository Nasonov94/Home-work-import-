from application.salary import calculate_salary
from application.bd.people import get_employees
import datetime 
from faker import Faker

if __name__ == '__main__':

  two = get_employees()
  one = calculate_salary()
  three = datetime.date.today()
  print(three) 
  fake = Faker("ru_RU")
  print("Имя:", fake.name())
