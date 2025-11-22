from tabulate import tabulate


def performance(data):
  result = {}

  for item in data:
    position = item['position']
    performance = float(item['performance'])
    
    if position not in result:
      result[position] = [performance]
    else:
      result[position].append(performance)

  for key in result.keys():
    result[key] = round(sum(result[key]) / len(result[key]), 2)
  
  result = sorted(result.items(),
                       key=lambda item: item[1],
                       reverse=True)
  
  return tabulate(result,
               headers=['', 'position', 'performance'],
               showindex=range(1, len(result) + 1))

reports = {'performance': performance}
