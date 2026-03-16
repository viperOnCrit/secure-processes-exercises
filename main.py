
from openpyxl import load_workbook
# 1. Write a function/method to read the data in `data.xlsx` using a standard library 
# claude recommended openpyxl and gave me the basic parsing function
def openFile(fileName):
    wb = load_workbook(fileName)
    return wb.active



# 2. Using the data answer the following queries: 
# - 2.i. The number of users who has `777` permission for all files
def isAll777(user):
    for i in range(1,len(user)):
        if user[i] != 777:
            return False
    return True
# - 2.ii. The number of users who has `777` permission for at least with one file   
def isHas777(user):
    for i in range(1,len(user)):
        if user[i] == 777:
            return True
    return False
# - 2.iii. The number of users who has `444` permission for all files
    # isAll444(user)
def isAll444(user):
    for i in range(1,len(user)):
        if user[i] != 444:
            return False
    return True
        # if one is not 444, instantly stop and return false
        # else if all complete, return true
# - 2.iv. The number of users who has `444` permission for at least with one file
def isHas444(user):
    for i in range(1,len(user)):
        if user[i] == 444:
            return True
    return False
# - 2.v. The number of users who has read permission for at least one file (test for 555, 444, and 777)
        # (1 is x, 2 is w, 4 is r)
def isReadPerms(user):
    for i in range(1,len(user)):
        if (user[i] == None):
            continue
        # this takes the bit in the 2^2 position in binary, if its 1, that means read perms is available
        dataList =  [int(digit) for digit in str(user[i])]
        for i in range(len(dataList)):
            binary_data = '{0:03b}'.format(dataList[i])
            if int(binary_data[0]) == 1:
                return True
    return False
            # start with var set to false, 
            # if one is not blank, set to true 
            # return var
# - 2.vi. The number of users who has NO permission for all files
def isNoPerms(user):
    for i in range(1,len(user)):
        if user[i] != None:
            return False
    return True
        # if one is not none, instantly stop and return false
        # else if all complete, return true    
# 3. Construct a hashmap to store the users' and their access control permissions for users who have permission for at least 2 files. 
# 4. Export the hashmap to a YAML file.  



worksheet = openFile("data.xlsx")
for row in worksheet.iter_rows(values_only=True):
    print(str(row) + str(isAll777(row)))
