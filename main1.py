# 2. 3 rəqəmli ədəd daxil edilir. Ədədin rəqəmlərinin cəmini tapın.

eded = int(input("3 reqemli eded daxil edin?: "))

teklik = eded % 10
onluq = eded // 10 % 10
yüzlük = eded // 100

print(f"{teklik+onluq+yüzlük}")