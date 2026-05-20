def convert_to_title_case(chuoi):
    tu_moi = []
    for tu in chuoi.split():
        tu_moi.append(tu[0].upper() + tu[1:])
    return " ".join(tu_moi)
chuoi_input = input("Nhập chuỗi: ")
chuoi_output = convert_to_title_case(chuoi_input)
print("Chuỗi sau khi đã được chuyển đổi: ", chuoi_output)
