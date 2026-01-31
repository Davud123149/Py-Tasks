# 4. 3 rəqəmli ədəd daxil edilir. Onu tərsinə çevirən proqram yazın.
# 379 yazılır ekrana 973 çıxmalıdır.

eded = int(input("3 reqemli eded daxil edin: "))

teklik = eded % 10
onluq = eded // 10 % 10
yüzlük = eded // 100

print(teklik,onluq,yüzlük,sep="")