# 1. İstifadəçi inputdan saniyə daxil edir.
# O saniyənin neçə saat neçə dəq və neçə saniyə olduğunu tapın.
# Məsələn input -> 3665, output -> 1 saat 1 dəqiqə 5 saniyə 


vaxt = int(input("vaxtı daxil edin?: "))

saniye = vaxt % 60
saat = vaxt // 3600
deqiqe = (vaxt - saniye - saat*3600)//60

print(f"{saat} saat {deqiqe} deqiqe {saniye} saniye ")