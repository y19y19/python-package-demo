#from utils import say_hello
#from core import SpinCalculator

from python_package_demo.utils import say_hello
from python_package_demo.utils import SpinCalculator

def main():
    print("Running python-package-demo CLI...")
    
    print(say_hello("user"))

    calc = SpinCalculator(value=0.5)
    result = calc.compute([0, 1, 2, 3])

    print("Computation result:", result)

