
def Cat_Ho_Ten(s):
    s = s.strip()
    ho_ten = s.split()
    ho = " ".join(ho_ten[0:-1])
    ten = ho_ten[-1]
    return ho, ten

s = input("Nhập Họ và Tên: ")
ho, ten = Cat_Ho_Ten(s)
print("Họ: ", ho)
print("Tên: ", ten)
    