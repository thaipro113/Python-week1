s = input("Nhập chuỗi: ")
s = s.replace(" ", "")


for i in set(s):
    so_lan = s.count(i)
    print(f"Ký tự '{i}' xuất hiện {so_lan} lần.")