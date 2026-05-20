# cach 1 dung ham title() de chuyen doi chuoi sang dang title case
def convert_to_title_case(chuoi):
    return chuoi.title()
chuoi_input = input("Nhập chuỗi: ")
chuoi_output = convert_to_title_case(chuoi_input)
print("Chuỗi sau khi đã được chuyển đổi: ", chuoi_output)
# cach 2 duyet tung tu trong chuoi va chuyen doi chu cai dau thanh chu hoa
def convert_to_title_case(chuoi):
    tu_moi = []
    for tu in chuoi.split():
        tu_moi.append(tu[0].upper() + tu[1:].lower())
    return " ".join(tu_moi)
chuoi_input = input("Nhập chuỗi: ")
chuoi_output = convert_to_title_case(chuoi_input)
print("Chuỗi sau khi đã được chuyển đổi: ", chuoi_output)

