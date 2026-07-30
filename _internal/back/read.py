import openpyxl

# book = openpyxl.open("input.xlsx", read_only=True)
# sheet = book.active

# book_second = openpyxl.open("input_second.xlsx", read_only=True) 
# sheetInfo = book_second.active

# book_order = openpyxl.open("input_second.xlsx", read_only=True)
# sheet_order = book_order.active 

# desired_order = []
# for row in sheet_order.iter_rows(
#     min_row=2,           
#     min_col=13,           
#     max_col=13,         
#     values_only=True    
# ):
#     cell_value = row[0] 
#     if cell_value is None:

#         break
#     desired_order.append(cell_value)
# # book_order.close()

# book_main = openpyxl.open("input.xlsx", read_only=True)
# sheet_main = book_main.active

# first_row = []
# for row in sheet_main.iter_rows(min_row=1, max_row=1, values_only=True):
#     first_row = list(row)
#     break 

# new_order = []
# for header in desired_order:
#     idx = first_row.index(header)
#     new_order.append(idx)
    
# all_rows = []
# for row in sheet_main.iter_rows(values_only=True):
#     all_rows.append(list(row))

# swapped_data = []
# for original_row in all_rows:
#     new_row = [original_row[idx] for idx in new_order]
#     swapped_data.append(new_row)

# book_main.close()

# class FakeCell:
#     def __init__(self, value):
#         self.value = value


# class SwappedSheet:
#     def __init__(self, data):
#         self._data = data

#     def __iter__(self):
#         for row_values in self._data:
#             yield tuple(FakeCell(v) for v in row_values)


# sheet = SwappedSheet(swapped_data)

# ================================================================
# Пункт 1: получаем желаемый порядок заголовков из input_second.xlsx
# (столбец N, начиная со строки 2)
# ================================================================
book_order = openpyxl.open("input_second.xlsx", read_only=True)
sheet_order = book_order.active

desired_order = []
for row in sheet_order.iter_rows(
    min_row=2,          # пропускаем первую строку
    min_col=14,         # столбец N (A=1 => N=14)
    max_col=14,
    values_only=True
):
    cell_value = row[0]
    if cell_value is None:
        break
    desired_order.append(cell_value)
# Книгу book_order НЕ закрываем, чтобы sheetInfo оставался доступен

# ================================================================
# Пункт 2: читаем первую строку основного файла и строим new_order
# ================================================================
book_main = openpyxl.open("input.xlsx", read_only=True)
sheet_main = book_main.active

first_row = []
for row in sheet_main.iter_rows(min_row=1, max_row=1, values_only=True):
    first_row = list(row)
    break

new_order = []
for header in desired_order:
    idx = first_row.index(header)  # заголовки гарантированно присутствуют
    new_order.append(idx)

# ================================================================
# Пункт 3: читаем все строки основного листа и переставляем столбцы
# ================================================================
all_rows = []
for row in sheet_main.iter_rows(values_only=True):
    all_rows.append(list(row))

swapped_data = []
for original_row in all_rows:
    new_row = [original_row[idx] for idx in new_order]
    swapped_data.append(new_row)

book_main.close()   # основную книгу можно закрыть — данные уже в памяти

# ================================================================
# Пункт 4: создаём фальшивый лист, совместимый с index.py
# ================================================================
class FakeCell:
    """Имитирует ячейку openpyxl, предоставляя атрибут .value"""
    def __init__(self, value):
        self.value = value


class SwappedSheet:
    """Итерируемый объект, который ведёт себя как Worksheet (read_only)"""
    def __init__(self, data):
        self._data = data

    def __iter__(self):
        for row_values in self._data:
            yield tuple(FakeCell(v) for v in row_values)


# Подменяем sheet: теперь это переставленные данные
sheet = SwappedSheet(swapped_data)

# Делаем sheetInfo доступным для импорта (указывает на лист из input_second.xlsx)
sheetInfo = sheet_order

book_third = openpyxl.open("DB/МИ3280-2010.xlsx", read_only=False)
sheet1 = book_third.active

book_fourth = openpyxl.open("DB/Р 1323565.2.001-2018.xlsx", read_only=False)
sheet2 = book_fourth.active

book_5 = openpyxl.open("DB/Р 50.2.032-2004.xlsx", read_only=False)
sheet3 = book_5.active

book_6 = openpyxl.open("DB/Термометры ИК.xlsx", read_only=False)
sheet4 = book_6.active

book_7 = openpyxl.open("DB/Термометры медицинские.xlsx", read_only=False)
sheet5 = book_7.active