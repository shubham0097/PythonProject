class Animal():
    def speak(self):
        return "meow meow!!"


class Dog():

    def speak(self):
        return "woof woof!!"


def call_class(cls):
    print(cls.speak())

call_class(Dog())

