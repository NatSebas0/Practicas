from datetime import datetime
from datetime import time
from datetime import timedelta

year_2026 = datetime(2023,1,1)

def print_date(date):
    print(date.year)
    print(date.month)
    print(date.day) 
    
print_date(year_2026)


current_time = time()

print(current_time.hour)
print(current_time.second)




start_timedelta = timedelta(200, 100, 100, weeks=10)
end_timedelta = timedelta(300, 100, 100, weeks=13)

print(end_timedelta - start_timedelta)
print(end_timedelta + start_timedelta)


