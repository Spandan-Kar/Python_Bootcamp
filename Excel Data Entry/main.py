import openpyxl
from openpyxl import Workbook, load_workbook

book = load_workbook('data_entry.xlsx')
sheet = book.active

print(sheet['A2'].value)

sheet['A2'].value = 'Bubun'

book.save('data_entry.xlsx')