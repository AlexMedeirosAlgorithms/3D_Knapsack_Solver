### CSC6023 - Module 04 - Programming Assignment
### Copyright Alexander Medeiros 02/09/2024

"""
This program is designed to solve the 3D knapsack problem. The program tries to maximize the total value within the volumetric constraints of the knapsack. 

Methods:

    'open_csv(filename)' - argument is a string, which is the filename accessed by the reader. The lines of the csv are read, and stored in a variable 'data', the array is returned. 
    'knapsack(array, value)' - arguments are: an array of items in the format [name, value, height, width, depth], and the value representing the cubic volume limit of the knapsack.
        The variables 'ans','names','cubic_total','profit' are returned. 
    'main()' - calls the 'open_csv()' and 'knapsack()' methods; prompts the user for a value, opens the items.csv file and passes the data to 'knapsack()'. The output of 'knapsack'
        is built into a string, then prints out the string for the user with the results. 

Description:

'open_csv()'-
    A csv file named 'items.csv' is imported into the program and stored in an array called 'data' in the format [name, value, height, width, depth]. 'data' is returned. 

'main()'-
    'open_csv()' is called, and the 'data' is stored in a variable called 'items'. The user is prompted to enter a value for the size limit in 
    terms of cubic inches for the knapsack. The value is stored in a variable 'cubic_limit'. The 'knapsack()' method is called, and the output is stored in variables
    'ans','names','cubic_total','profit'. A string variable is initialized built using the program outputs. The unique items from 'names' are stored in a list called 'used_items'.
    The amount of instances of each used item are counted, and the count + item name are added to the string. The 'profit' is added to the string, along with the remainder
    of the ('cubic_limit'-'cubic_total') difference. The string is then printed for the user. 

'knapsack()'-
    The 'items' array and 'cubic_limit' value are provided to the 'knapsack' method as arguments. 
    The knapsack method will store the length of the list in a variable "length", and initialize a variable 'rvvni' to store the items.
    The method loops through the list, stores the ratio of the value/volume of each item, value of each item, the calculated volume of each item,
    and the name of the item in a new list. 
    The list 'rvvni is sorted in ascending order by the ratio of (value/volume), then an index is inserted into the list to keep track of the items. 
    A variable 'ans' and 'names' is initialized to store the items chosen. 
    A variable 'cubic_total' and 'profit' accumulate the total volume occupied and the value of the accumulated items.
    A variable 'found' stores a bool and is used as an indicator for a while loop.
    The while loop continues until no item meets the criteria to fit within the knapsack, which is set by the cubic limit and the accumulated volume. 
    The indicator 'found' is set to False on each iteration of the loop, and is reset to true if an item fits within the remaining volume of the knapsack. 
    The the item meets the criteria, the item is added to the 'ans' list and and 'names' list. The volume and value of the item is added to each accumulator. 
    The method returns the 'ans, 'names, 'cubic_total', and 'profit' values.
"""

# Import necessary packages 
import csv 

# Open csv file 
def open_csv(filename):
    file = open(filename, "r") # open filepath
    data = list(csv.reader(file, delimiter=",")) # store contents of csv in 'data' variable
    file.close() # close the file
    return data # return the data

# 3D knapsack method - Greedy approach
def knapsack(list, cubic_limit): # arguments are array of items [value, height, width, depth], and volumetric limit in cubic inches
    
    length = int(len(list)) # variable to store length of list
    
    rvvni = [] # variable to store ratio of value/volume, item value, item volume, item name, index

    for i in range(length): # calculate volumes from height, width, depth values and append to 'rvvni' list along with item value and name 
        volume = int(list[i][2])*int(list[i][3])*int(list[i][4]) # height * width * depth = volume
        value = int(list[i][1]) # item value
        name = list[i][0] # item name
        rvvni.append([(value/volume) , value , volume , name])  #(value/volume) - i=0, value - i=1, volume - i=2, name - i=3

    rvvni.sort(reverse=True) # sort the values based on the ratio
    
    for i in range(length): # insert index values into sorted list
       rvvni[i].insert(4,i) #index - i=4

    ans = [] # the list of added items
    cubic_total = 0 # total cubic volume capacity
    profit = 0 # profit accumulator
    names = []
    found = True # finder

    while (found): # loop until no fitting item is found
        found = False
        for item in rvvni: # loop through items to search for an item to add
            if (item[2] + cubic_total) <= cubic_limit: # if the item fits within the limit
                names.append([item[3],item[4]]) # store the item name, and index into 'names' list
                ans.append(item[4]) # add item index to the answers list
                profit += item[1] # accumulate the profit from the item
                cubic_total += item[2] # accumulate the volume used
                found = True # set the finder to True   
                break
            
    return ans,names,cubic_total,profit # return the results
  
def main(): 
   
    items = open_csv('items.csv') # open the csv, import the lines into a list
    
    try:
        cubic_limit=int(input('Enter a knapsack volume capacity: ')) # prompt user to enter the volume capacity, store it as 'cubic_limit'

        ans,names,cubic_total,profit = knapsack(items, cubic_limit) # compute the result providing the items list and volume capacity as arguments
        
        string = "The suggested items are: " # create a result string
        
        used_items = [] # list to store the resulting used items

        for x in names: # store each items used 
            if x not in used_items:
                used_items.append(x) 
        
        for y in used_items: # for each used item, determine how many times it was used, and add it to the string
            string +=f'{ans.count(y[1])} {y[0]}, '
        
        string += f'with a total value of ${profit}. There were {cubic_limit-cubic_total} cubic inches left unused.' # add the final string including the profits and leftover capacity
        
        print(string) # print the result for the user

    except: # handle other inputs
        main()
   
if __name__=="__main__":
    main()