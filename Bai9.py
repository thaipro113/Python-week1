def is_palindrome(s):
    s_chuan = s.lower().replace(" ", "")
    l = []
    for i in s_chuan:
        l.append(i)
    
    l.reverse()
    dx = ''.join(l)
    
    if dx == s_chuan:
        return True
    else:
        return False


a = input("Nhập chuỗi: ")

if is_palindrome(a):
    print("Đây là chuỗi đối xứng")
else:
    print("Đây KHÔNG PHẢI là chuỗi đối xứng")