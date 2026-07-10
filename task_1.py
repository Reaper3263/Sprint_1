data = '1h 45m,360s,25m,30m 120s,2h 60s'

result = 0

for i in data.split(','):
    for j in i.split():
        if 'h' in j:
            hours = int(j.replace('h', ''))
            result += hours * 60
        elif 'm' in j:
            minutes = int(j.replace('m', ''))
            result += minutes
        elif 's' in j:
            seconds = int(j.replace('s', ''))
            result += seconds / 60

print(result)
