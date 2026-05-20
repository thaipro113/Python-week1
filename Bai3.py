s = input("Nhập chuỗi: ")
s = s.replace(" ", "")

ky_tu_max = ""
so_lan_max = 0 

for i in s:
    so_lan = s.count(i)
    if so_lan > so_lan_max:
        so_lan_max = so_lan
        ky_tu_max = i

cac_ky_tu_dat_max = []
for i in set(s):
    if s.count(i) == so_lan_max:
        cac_ky_tu_dat_max.append(i)

if len(cac_ky_tu_dat_max) > 1:
    print("Không có ký tự xuất hiện nhiều nhất (các ký tự có số lần xuất hiện bằng nhau).")
else:
    print("Ký tự xuất hiện nhiều nhất: ", ky_tu_max)