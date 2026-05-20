def reverse_string(s):
    s_list = s.split()
    s_list.reverse()
    return " ".join(s_list)

s = input("Nhập chuỗi: ")
s_reversed = reverse_string(s)
print("Chuỗi sau khi đã được đảo ngược: ", s_reversed)

