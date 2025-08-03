
# 1. import module_name
import car_module
car1 = car_module.make_car('subaru', 'outback', color='blue', tow_package=True)
print(car1)

# 2. from module_name import function_name
from car_module import make_car
car2 = make_car('toyota', 'camry', color='red')
print(car2)

# 3. from module_name import function_name as fn
from car_module import make_car as mk
car3 = mk('ford', 'mustang', color='yellow', convertible=True)
print(car3)

# 4. import module_name as mn
import car_module as cm
car4 = cm.make_car('honda', 'civic', hybrid=True)
print(car4)

# 5. from module_name import *
from car_module import *
car5 = make_car('bmw', 'x5', electric=False)
print(car5)
