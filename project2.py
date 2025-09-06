import pandas as pd
csv_data = pd.read_csv("D:\projects\data.csv")
print("Csv data: ")
print(csv_data)
csv_data.to_excel("data_output.xlsx",index = False)
excel_data = pd.read_excel("data_output.xlsx")
print("\nExcel Data: ")
print(excel_data)
