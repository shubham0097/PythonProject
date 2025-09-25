from collections import UserDict
from custom_exceptions.custom_example import Type_Exception


class Usr_dict(UserDict):

    def __setitem__(self, key , value):
        if isinstance(key, str):
            super().__setitem__( key, value )
        else:
            raise Type_Exception("key should be of string type", 400)

    def __delitem__(self, key):
        raise RuntimeError("Deletion is not allowed")