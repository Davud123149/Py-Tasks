# 3. Istifadəçi məbləğ, faiz və il daxil edir. 
# Kredit hesablayırsız. Faiz hər ay üzərinə gəlir məsələn
# məbləğ 100 faiz 10 dursa. 1 ci ay 110 2 ci ay 121 3 cü ay 133 edir
# yekunda nə qədər ödəyəcək tapın.
import math

məbləğ,faiz,il = map(int , input("daxil edin: ").split())
#100    10   1 => ay = 12
ay = 0

while ay < il*12:
    ay = ay + 1
    məbləğ = məbləğ*(1+faiz/100)

print(math.floor(məbləğ))