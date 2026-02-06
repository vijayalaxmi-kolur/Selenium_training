from openpyxl import Workbook

workbook=Workbook()

worksheet=workbook.active

worksheet.title='sheet1'

datalist=[
   ['name','city','id','ph_no'],
   ['vijaya','bengaluru','1234','98765439'],
   ['saitej','mumbai','5678','0987652'],
   ['uma','chennai','8970','65789']]

for data in datalist:
    worksheet.append(data)

workbook.save(r'C:\Users\Admin\PycharmProjects\selenium_training\writing_excel\write_excel.xlsx')
