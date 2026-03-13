# claude recommended openpyxl and gave me the basic pasring function
from openpyxl import load_workbook

wb = load_workbook("data.xlsx")
ws = wb.active

for row in ws.iter_rows(values_only=True):
    print(row)

# 1. Write a function/method to read the data in `data.xlsx` using a standard library 
# 2. Using the data answer the following queries: 
# - 2.i. The number of users who has `777` permission for all files
    # isAll777(user)
        # if is not 444, instantly stop and return false
        # else if all complete, return true
# - 2.ii. The number of users who has `777` permission for at least with one file   
    # isHas777(user)
            # start with var set to false, 
            # if one is 777, set to true 
            # return var
# - 2.iii. The number of users who has `444` permission for all files
    # isAll444(user)
        # if one is not 444, instantly stop and return false
        # else if all complete, return true
# - 2.iv. The number of users who has `444` permission for at least with one file
        # isHas444(user)
            # start with var set to false, 
            # if one is 444, set to true 
            # return var
# - 2.v. The number of users who has read permission for at least one file ASK TEACH IF THIS IS 444
        # (1 is x, 2 is w, 4 is r)
        # isReadPerms(user)
            # start with var set to false, 
            # if one is not blank, set to true 
            # return var
# - 2.vi. The number of users who has NO permission for all files
        # isNoPerms(user)
        # if one is not 000, instantly stop and return false
        # else if all complete, return true    
# 3. Construct a hashmap to store the users' and their access control permissions for users who have permission for at least 2 files. 
# 4. Export the hashmap to a YAML file.  
