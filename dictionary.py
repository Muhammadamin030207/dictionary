# 1-vazifa Dictionary --> yaratib unga 5 ta element qo'shish
dict1 = {"ism":"Muhammadamin", "familiya":"Xakimjonov", "yosh":"15", "IT sohasi": "python", "qiziqishi":"Algebra"}

# 2-vazifa kalit kiritishni so'rab  va u kalitga tegishli qiymatni chiqarish
kalit = input("Kalitni kiriting: ")   
qiymat = dict1.get(kalit)             

if qiymat:                         
    print(f"{kalit} ning qiymati: {qiymat}")
else:
    print("Bu mavjud emas!")


# 3-vazifa Dictionary --> dan bo'yicha pop() --> ya'ni kiritilgan kalitdagi qiymatini qo'shib o'chirish
print(dict1.pop("familiya"))

# 4-vazifa Dictionary --> barcha kalit va qiymatlarni alohida chiqarish key(), values().
print(dict1.keys())
print(dict1.values())
print(dict1.items())

# 5-vazifa Dictionary --> ustida for yordamida barcha elementni chiqarish
for kalit in dict1.keys():
 print(kalit)
