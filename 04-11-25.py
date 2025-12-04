##with open (r"C:\Users\Devdatta Thorat\OneDrive\Desktop\Python\product_search_data_1000.txt") as file:
##    print(file.read().count("IP Address"))
##

#---––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––
### total number of ip adress in file
##with open (r"C:\Users\Devdatta Thorat\OneDrive\Desktop\Python\product_search_data_1000.txt") as file:
##    print(file.read().count("IP Address"))

#---––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––
from time import sleep
###total number of unique ip address in file
##
##IP_Address=[]
##with open (r"C:\Users\Devdatta Thorat\OneDrive\Desktop\Python\product_search_data_1000.txt") as file:
##    for v in file:
##        IP_Address.append(v.split()[2].rstrip(','))
##
##IP_Address_count={IP:IP_Address.count(IP) for IP in IP_Address}
##sorted_ip= sorted(IP_Address_count,key=lambda IP:IP_Address_count[IP])
##print(f'total number of IP address in file{len(IP_Address)}')
##print(f'total number of Unique IP address in file{len(set(IP_Address))}')
##    
###---––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––
###most reapted ip address
##print(f'most reapted ip address{sorted_ip[-1]}')
##
###---––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––
###least reapted ip address
##print(f'most reapted ip address{sorted_ip[0]}')


###---––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––
###---––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––
###---––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––


#total number of unique ip address in file

IP_Address=[]
with open (r"C:\Users\Devdatta Thorat\OneDrive\Desktop\Python\product_search_data_1000.txt") as file:
    for v in file:
        IP_Address.append(v.split()[2].rstrip(','))

IP_Address_count={IP:IP_Address.count(IP) for IP in IP_Address}
sorted_ip= sorted(IP_Address_count,key=lambda IP:IP_Address_count[IP])
print(f'total number of IP address in file{len(IP_Address)}')
print(f'total number of Unique IP address in file{len(set(IP_Address))}')
    
#---––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––
#most reapted ip address
print(f'most reapted ip address{sorted_ip[-1]}')

#---––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––
#least reapted ip address
print(f'most reapted ip address{sorted_ip[0]}')
