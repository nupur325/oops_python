# def decorator(func):
#     def wrapper():
#         print("Transaction initiated")
#         func
#         print("Transaction completed")
#     return wrapper

# @decorator
# def hello():
#     print("...Executing all steps")

# # @decorator
# # def hell():
# #     print("...Code2")
# hello()

def decorate(fx):
    def wrap(*args,**kwargs):
        print("Start")
        fx(*args,**kwargs)
        print("Stop")
    return wrap

@decorate
def hello():
    print("Executing...")

@decorate
def add(a,b):
    print(a+b)

hello()
add(4,5)
