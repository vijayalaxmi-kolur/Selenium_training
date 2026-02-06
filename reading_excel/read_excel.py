import xlrd
path=r'C:\Users\Admin\PycharmProjects\selenium_training\reading_excel\reg_data.xlsx'

def read_test_data():
    workbook=xlrd.open_workbook(path)
    worksheet=workbook.sheet_by_name('reg')
    rows=worksheet.get_rows()
    header=next(rows)
    d={}
    for ele in rows:
        d[ele[0].value]=ele[1].value

    return(d)
