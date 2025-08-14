ilksayi = int (input("Ilk Sayiniz Nedir? > "))
ikincisayi = int (input("Ikinci Sayiniz Nedir? > "))
islem = input("Isleminiz Nedir? (+ , - , x , / )")


if islem == '+':
    sonuc = ilksayi + ikincisayi
elif islem == '-':
    sonuc = ilksayi - ikincisayi
elif islem == 'x':
    sonuc = ilksayi * ikincisayi
elif islem == '/':
    if ikincisayi == 0:
        print("Sifira bolunemez!")
        sonuc = None
    else:
       sonuc = ilksayi / ikincisayi
else:
    print("Bir yerde yanlislik olabilir, kontrol ediniz.")

print(f"Sonucunuz: {sonuc}")
