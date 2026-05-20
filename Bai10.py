def doc_so_3_chu_so(n):
    chu_so = ["không", "một", "hai", "ba", "bốn", "năm", "sáu", "bảy", "tám", "chín"]
    
    tram = n // 100
    chuc = (n // 10) % 10
    don_vi = n % 10
    
    ket_qua = []
    
    ket_qua.append(chu_so[tram] + " trăm")
    
    if chuc == 0:
        if don_vi != 0: 
            ket_qua.append("lẻ")
    elif chuc == 1:     
        ket_qua.append("mười")
    else:               
        ket_qua.append(chu_so[chuc] + " mươi")
        
    if don_vi != 0:
        if don_vi == 1 and chuc > 1:    
            ket_qua.append("mốt")
        elif don_vi == 5 and chuc > 0:  
            ket_qua.append("lăm")
        else:
            ket_qua.append(chu_so[don_vi])
            
    return " ".join(ket_qua)

while True:
    try:
        so_nhap = int(input("Nhập vào một số có 3 chữ số (100-999): "))
        if 100 <= so_nhap <= 999:
            print("Cách đọc:", doc_so_3_chu_so(so_nhap))
            break
        else:
            print("Vui lòng chỉ nhập số có ĐÚNG 3 chữ số!")
        
    except ValueError:
        print("Vui lòng nhập một số nguyên hợp lệ!")