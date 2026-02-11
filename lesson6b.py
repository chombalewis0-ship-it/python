# importing lesson 6a inside this module lesson 6b
# method 1

# import module

import lesson6a

lesson6a.add()

lesson6a.subtract()

# lesson6a.add()
# lesson6a.subtract()

# method 2
# from....import
from lesson6a import add,subtract

add()
subtract()

# If you want to import everything use
# from lesson6a import*