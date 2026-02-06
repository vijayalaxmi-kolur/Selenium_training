## to read the file we use xlrd
##insatll pip install xlrd==1.2.0

import xlrd
path=r'C:\Users\Admin\PycharmProjects\selenium_training\writing_excel\write_excel.xlsx'

#open the excel file

workbook=xlrd.open_workbook(path) #created a book object

#open the worksheet

worksheet=workbook.sheet_by_name('sheet1') #created a sheet object

#convert the sheet object to generator object

rows=worksheet.get_rows()

header=next(rows) # to not to print header we use next

# for ele in rows:
#     print(ele)

# to unpack it in list

# for ele in rows:
#     print(ele[0],ele[1],ele[2],ele[3])

#to get the value from key value pair

for ele in rows:
    print(ele[0].value,ele[1].value,ele[2].value,ele[3].value)

# vijaya bengaluru 1234 98765439
# saitej mumbai 5678 0987652
# uma chennai 8970 65789

# to print first column

# for ele in rows:
#     print(ele[0].value)
#
# vijaya
# saitej
# uma



