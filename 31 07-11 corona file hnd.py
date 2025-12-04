##from time import sleep
##from csv import reader,DictReader
##
##country_covid_cases={}
##with open(r"C:\Users\Devdatta Thorat\OneDrive\Desktop\Python\files\covid-data(1).csv") as file:
##    for data in DictReader(file):
##        if data['location'] not in country_covid_cases:
##            country_covid_cases[data['location']]=int(data['new_cases'])
##        else:
##            country_covid_cases[data['location']]+=int(data['new_cases'])
##print(country_covid_cases)
##
####total=sum(map(lambda country:country_covid_cases[country],country_covid_cases))
####print(f'the total number of total cases {total}')
##
##
###------------------------------------------------------------------------------------------------------------
##def total():
##    t=0
##    with open (r"C:\Users\Devdatta Thorat\OneDrive\Desktop\Python\files\covid-data(1).csv") as file:
##        h=next(file)
##        for data in reader(file):
##            t+=int(data[5])
##    return t
##
##print(total())
##            
###------------------------------------------------------------------------------------------------------------
##sorted_country_covid_cases=sorted(country_covid_cases, key=lambda country:country_covid_cases[country])
##print(f'most covid cases country: {sorted_country_covid_cases[-1]}')
##
###------------------------------------------------------------------------------------------------------------
##
##print(len({country:country_covid_cases[country] for country in country_covid_cases
##           if country_covid_cases[country]<10000}))


###------------------------------------------------------------------------------------------------------------


##python_data=[10,20,30,40]
##import pickle
##
##binary_data=pickle.dumps(python_data)
##with open('userdata.txt','wb+') as file:
##    file.write(binary_data)
##    file.seek(0)
##    by_data_file=file.read()
##    py_data_file=pickle.loads(by_data_file)
##    print(py_data_file)
##

###------------------------------------------------------------------------------------------------------------

encoded=[10,20,30,40]
import pickle

binary_data=pickle.dumps(encoded)
with open('userdata.txt','wb+') as file:
    file.write(binary_data)
    file.seek(0)
    by_data_file=file.read()
    py_data_file=pickle.loads(by_data_file)
    print(type(py_data_file)) 
    print((py_data_file))  ## type data is<class 'str'>


###------------------------------------------------------------------------------------------------------------

py_data=[10,20,30,40]
import json

js_data=json.dumps(py_data)
with open('data.json','w+') as file:
    file.write(js_data)
    file.seek(0)
    j_data=file.read()
    p_data=json.loads(j_data)
    print(type(p_data)) 
    print(p_data)  ## type data is<class 'str'>

###------------------------------------------------------------------------------------------------------------
##data="{'a':1,'b':2}"
##
##import pickle
##
##binary_data=pickle.dumps(data)
##with open('userdata.txt','wb+') as file:
##    file.write(binary_data)
##    file.seek(0)
##    by_data_file=file.read()
##    py_data_file=pickle.loads(by_data_file)
##    print(py_data_file(a))
