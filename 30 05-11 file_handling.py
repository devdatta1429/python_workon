from time import sleep
##last_messages=set()
##
##with open (r"C:\Users\Devdatta Thorat\OneDrive\Desktop\Python\sample A13.log") as file:
##    for line in file:
##        if line.strip():
##            last_messages.add(line.split()[2])
##print((last_messages))

##messages=lambda path:[line.split()[2] for line in open(path) if line.strip()]
##
##last_messages=messages(r"C:\Users\Devdatta Thorat\OneDrive\Desktop\Python\sample A13.log")
##
##print(set(last_messages))

#---------------------------------------------------------------------------------------
##with open('Emp.csv','a') as file:
##    file.write('ID,NAME,AGE,SALARY\n')
##    file.writelines(['101,steve,26,100\n','102,allen,27,200\n'])

#---------------------------------------------------------------------------------------
##lst_emps_data=[]
##with open(r"C:\Users\Devdatta Thorat\OneDrive\Desktop\Python\employees.csv") as file:
##    head_row=next(file)
##    for emp_data in file:
##        lst_data=emp_data.split(',')
##        types=[str,str,str,int]
##        lst_emps_data.append([data for tp,data in zip(types,lst_data)])
##print(lst_emps_data)
##
##



##def lst_emps_data(path):
##    lst_emps_data=[]
##    with open(path) as file:
##        
##        head_row=next(file)
##        for emp_data in file:
##            
##            
##            lst_data=emp_data.split(',')
##            types=[str, str, str,int]
##            lst_emps_data.append([tp(data) for tp,data in zip(types,lst_data)])
##    return lst_emps_data
##lst_emps_data=lst_emps_data(r"C:\Users\Devdatta Thorat\OneDrive\Desktop\Python\employees.csv")
##    
##total_pay=sum(map(lambda emp:emp[-1],lst_emps_data))
##print(total_pay)
##
##total_male = sum(1 for emp in lst_emps_data if emp[1] == "male")
##print(total_male)
##
####
######total=sum(map(lambda emp:emp[-1],lst2))
######print(f'total salary of all the emps is {total}')
########################################################################################
##gender=map(lambda emp:emp[1],lst_emps_data)
##Genders=list(gender)
##print({gender:Genders.count(gender) for gender in Genders})
##print()
##
##
###---------------------------------------------------------------------------------------
###---------------------------------------------------------------------------------------
###------------------------------------06/11/25-----------------------------------
###-----------------------------------covid data----------------------------------------
###---------------------------------------------------------------------------------------
##
###----------no of employee in each team------------

##teams=[value[2] for value in lst_emps_data]
##print({team:teams.count(team) for team in teams})
##


###======================
##########teams_count=[]
##########for value in lst_emps_data:
##########    if value[2] not in team_count:
####        ===code is remaining for above code
##



###--------------max salary-----------------------------
##sorted_based_on_salary=sorted(lst_emps_data,key=lambda emp:emp[-1])
##print(sorted_based_on_salary[-1])
##




###---------------------------------------------------------------------------------------
##from csv import reader
##lst_emps=[]
##with open (r"C:\Users\Devdatta Thorat\OneDrive\Desktop\Python\employees.csv") as file:
##    rows=reader(file)
##    head_row=next(rows)
##    for row in rows:
##        lst_emps.append([tp(data) for tp,data in zip([str,str,str,int],row)])
##
##print(lst_emps)


###---------------------------------------------------------------------------------------
##from csv import DictReader
##
##total=0
##with open (r"C:\Users\Devdatta Thorat\OneDrive\Desktop\Python\employees.csv") as file:
##    for emp in DictReader(file):
##        total=total + int(emp['pay'])
##print(total)


###---------------------------------------------------------------------------------------
###-----------------------------------covid data----------------------------------------
###---------------------------------------------------------------------------------------

#Q1]total number of covid cases in entire world
#q2]covid cases by country
#which country is affected with the highest number of covid cases
#how many countries are affected with less than10k covid cases


##from time import sleep
##
##with open (r"C:\Users\Devdatta Thorat\OneDrive\Desktop\Python\files\product_search_data_1000.txt") as file:
##    for line in file:
##        print(line.split()[2],[5],[6],[8],[9])
##        sleep(1)


###-------------------------------------chatgpt--------------------------------------------------
##from time import sleep
##
##with open (r"C:\Users\Devdatta Thorat\OneDrive\Desktop\Python\files\product_search_data_1000.txt") as file:
##    with open('product_search_data_1000.csv', 'w') as receiver:
##        for line in file:
##            lines = line.strip()
##            receiver.write(lines + "\n")

##-----------------------------------------------------------------------------------
##from time import sleep
##from csv import DictReader
##
##with open(r"C:\Users\Devdatta Thorat\OneDrive\Desktop\Python\files\product_search_history.txt") as sender:
##    data=sender.readlines()
##    with open('product_search_data_1000.csv', 'w') as reciever:
##        reciever.writelines(data)


            
##-----------------------------------------------------------------------------------
##with open('sample.txt','w+') as file:
##    file.writelines(['python\n','sql\n','web tech\n'])
##    file.seek(0)
##    print(file.read())



##-----------------------------------------------------------------------------------
with open('sample.txt','r+') as file:
    print(file.read())
    file.write('\nsteve jobs\n')
    file.writelines(['bill gates\n','tim cook\n','tony stark\n'])


##-----------------------------------------------------------------------------------
with open('sample.txt','r+') as file:
    file.write('\nsteve jobs\n')
    file.writelines(['bill gates\n','tim cook\n','tony stark\n'])
    file.seek(0)
    print(file.read())
