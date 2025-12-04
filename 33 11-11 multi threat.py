##GIL -GLOBAL INTERPRETATION LOCK
##how to python manage the memory
from time import sleep
import threading
file1=r"C:\Users\Devdatta Thorat\OneDrive\Desktop\Python\files\sample.txt"
file2=r"C:/Users/Devdatta Thorat/OneDrive/Desktop/Python/files/employees.csv"

def read_data(file_path):
    with open(file_path) as file:
        for line in file:
            print(line)
            sleep(0.5)

thread1=threading.Thread(target=read_data ,args=(file1,))
thread2=threading.Thread(target=read_data ,args=(file2,))

thread1.start()
thread2.start()
thread1.join()
thread2.join()
print('threat is completed')



learn math random
usning random wap to otp
