from random import *
from time import *
print("Spin-To-Win!!!")
print("(Click OK to continue)")
input()
print("Steer the wheel! (press OK)")
input()
first = randint(1, 6)
second = randint(1, 6)
print("Steering...")
sleep(2)
if first == 1 and second == 1:
    print(first, second)
    print("You got: €20!")
else:
    print("You got a piece of *****!")
