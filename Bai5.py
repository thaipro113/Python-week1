
def check_number_and_character(s):
    ky_tu = []
    so = []
    s = s.replace(" ", "")
    for i in s:
        if i.isdigit():
            so.append(i)
        else:
            ky_tu.append(i)
    return ky_tu, so
s = input("Nhập chuỗi: ")
ky_tu, so = check_number_and_character(s)
print("Các ký tự trong chuỗi: ", ky_tu)
print("Các số trong chuỗi: ", so)
