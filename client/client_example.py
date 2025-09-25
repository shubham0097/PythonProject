from custom_exceptions.custom_example import Type_Exception
from service.service_example import Usr_dict

try:
    obj1 = Usr_dict({'a': 1})
    obj1['b'] = 2
    obj1[3] =2
except Type_Exception as ex:
    print(ex)