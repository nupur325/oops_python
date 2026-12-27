import threading
import time
# def task1():
#     print('Task 1')
# def task2():
#     print('Task 2')

# t1=threading.Thread(target=task1)
# t2=threading.Thread(target=task2)
# t1.start()      #Starts the thread
# t2.start()
# t1.join()       #Waits for the thread to finish
# t2.join()
# print('Main program')
#start() starts a thread. join() makes the main program wait until that thread finishes.

#Multi threading with sleep
def download():
    print('Downloading...')
    time.sleep(2)
    print('Done')
t1=threading.Thread(target=download)
t1.start()
t1.join()
print('Main')