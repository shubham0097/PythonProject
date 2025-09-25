class Dog:
    def speak(self):
        return 'quack!'

class Robot(Dog):
    def speak(self):
        return  'beep beep !!!!'


def make_speak(entity: Dog):
    print(entity.speak())


make_speak(Dog())
make_speak(Robot())