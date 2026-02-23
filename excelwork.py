import openpyxl as xl

wb= xl.load_workbook('transactions.xlsx')
sheet = wb['Sheet1']
cell = sheet['a1']
#or
cell = sheet.cell(1,3)
print(cell.value)

#so i want to access the price column and multiply by 0.35
for rows in range(2,sheet.max_row + 1):
    cell = sheet.cell(rows,3)
    total =cell.value * 0.9
    print(total)