def chuyen_doi_xen_ke(s):
    s_moi = ""
    for i in range(len(s)):
        if i % 2 == 0:
            s_moi += s[i].upper()
        else: 
            s_moi += s[i].lower()
    return s_moi
s = input("Nhập chuỗi: ")
s_moi = chuyen_doi_xen_ke(s)
print("Chuỗi sau khi đã được chuyển đổi: ", s_moi)