tich=0
l=[]
def tichso(tich):
        hang_dv=n%10
        hang_chuc=n%100//10
        hang_tram=n%1000//100
        hang_nghin=n%10000//1000
        hang_chuc_nghin=n%100000//10000
        hang_tram_nghin=n%1000000//100000
        hang_trieu=n%10000000//1000000
        if hang_chuc==0:
                tich=hang_dv
        elif hang_tram==0:
                tich=hang_dv*hang_chuc
        elif hang_nghin==0:
                tich==hang_dv*hang_chuc*hang_tram
        elif hang_chuc_nghin==0:
                tich=hang_dv*hang_chuc*hang_tram*hang_nghin
        elif hang_tram_nghin==0:
                tich=hang_dv*hang_chuc*hang_tram*hang_nghin*hang_chuc_nghin
        elif hang_trieu==0:
                tich=hang_dv*hang_chuc*hang_tram*hang_nghin*hang_chuc_nghin*hang_tram_nghin
        return tich
for n in range(1,1000000):
    if tichso(tich)<=40000 and tichso(tich)>=20000:
       l.append(n)
print(l)
