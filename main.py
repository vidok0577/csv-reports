import csv
import argparse

from reports import reports


parser = argparse.ArgumentParser(description='Список файлов и название отчета')
parser.add_argument('--files', nargs='+', required=True, help='Названия файлов')
parser.add_argument('--report', required=True, help='Название отчета')
files, report = vars(parser.parse_args()).values()

data = []

for file in files:
  
  try:
    with open(file, 'r') as csv_file:
      csv_reader = csv.DictReader(csv_file)
      data.extend([row for row in csv_reader])
  
  except FileNotFoundError:
    print(f"Ошибка: Файл {file} не найден")
  
  except Exception as e:
    print(f"Ошибка при обработке файла {file}: {e}")

if report in reports:
  response = reports[report]
  print(response(data))
else:
  print(f'Нет такого отчета {report}')
