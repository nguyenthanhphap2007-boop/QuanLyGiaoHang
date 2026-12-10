# services/mock_data.py
import random
import json
import os
from datetime import datetime, timedelta
import re
import string


from cau_hinh import HO_LIST, TEN_DEM_LIST, TEN_LIST, DIA_CHI_LIST, SAN_PHAM_NAME_LIST
from thuc_the.entities import QuyenTruyCap,TaiKhoan

def tao_ten_ngau_nhien():
    return f"{random.choice(HO_LIST)} {random.choice(TEN_DEM_LIST)} {random.choice(TEN_LIST)}"

def tao_sdt_ngau_nhien():
    return f"09{random.randint(10000000, 99999999)}"

def tao_khach_hang_ngau_nhien(so_luong=50):
    ds = []
    for i in range(1, so_luong + 1):
        ds.append({
            "ma_khach_hang": f"KH{i:03d}",
            "ten_khach_hang": tao_ten_ngau_nhien(),
            "so_dien_thoai": tao_sdt_ngau_nhien(),
            "dia_chi": random.choice(DIA_CHI_LIST)
        })
    return ds

def tao_san_pham_ngau_nhien(so_luong=50):
    ds = []
    for i in range(1, so_luong + 1):
        dac_tinh = []
        if random.random() > 0.7: dac_tinh.append("DacTinhDeVo")
        if random.random() > 0.8: dac_tinh.append("DacTinhGiaTriCao")
        ds.append({
            "ma_san_pham": f"SP{i:02d}",
            "ten_san_pham": f"{random.choice(SAN_PHAM_NAME_LIST)} Model {random.randint(100, 999)}",
            "gia_ban": float(random.choice([150000, 500000, 1200000, 4500000, 15000000, 25000000])),
            "trong_luong": round(random.uniform(0.2, 0.5), 1),
            "dac_tinh": dac_tinh 
        })
    return ds

def tao_nhan_vien_ngau_nhien(so_luong=15):
    ds = []
    for i in range(1, so_luong + 1):
        ds.append({
            "ma_nhan_vien": f"NV{i:02d}",
            "ten_nhan_vien": tao_ten_ngau_nhien(),
            "so_don_dang_giao": random.randint(0, 3),
            "gioi_han_don_hang": random.randint(4, 8)
        })
    return ds

def tao_don_hang_ngau_nhien(so_luong=50, ds_kh=None, ds_sp=None, ds_nv=None):
    ds = []
    trang_thai_list = ["Chờ xác nhận", "Đã xác nhận", "Đang giao", "Giao thành công", "Đã hủy", "Hoàn trả"]
    
    for i in range(1, so_luong + 1):
        ngay_tao = datetime.now() - timedelta(days=random.randint(1, 30), hours=random.randint(1, 12))
        lich_su = [[ngay_tao.isoformat(timespec='seconds'), "Chờ xác nhận"]]
        thoi_gian_hien_tai = ngay_tao
        tt_hien_tai = random.choice(trang_thai_list)
        if tt_hien_tai != "Chờ xác nhận":
            thoi_gian_hien_tai += timedelta(hours=random.randint(1, 5))
            lich_su.append([thoi_gian_hien_tai.isoformat(timespec='seconds'), "Đã xác nhận" if tt_hien_tai != "Đã hủy" else "Đã hủy"])
            
            if tt_hien_tai in ["Đang giao", "Giao thành công", "Hoàn trả"]:
                thoi_gian_hien_tai += timedelta(hours=random.randint(1, 5))
                lich_su.append([thoi_gian_hien_tai.isoformat(timespec='seconds'), "Đang giao"])
                
                if tt_hien_tai in ["Giao thành công", "Hoàn trả"]:
                    thoi_gian_hien_tai += timedelta(days=random.randint(1, 3), hours=random.randint(1, 12), minutes=random.randint(1, 59))
                    lich_su.append([thoi_gian_hien_tai.isoformat(timespec='seconds'), tt_hien_tai])

        ma_nv = None
        if tt_hien_tai in ["Đang giao", "Giao thành công", "Hoàn trả"]:
            ma_nv = random.choice(ds_nv)["ma_nhan_vien"]

        danh_sach_san_pham_don = []
        for _ in range(random.randint(1, 3)):
            sp = random.choice(ds_sp)
            danh_sach_san_pham_don.append({
                "ma_san_pham": sp["ma_san_pham"],
                "so_luong": random.randint(1, 5),
                "don_gia": sp["gia_ban"],
                "trong_luong": sp["trong_luong"],
                "phu_phi": 25000.0 if "DacTinhDeVo" in sp["dac_tinh"] else 0.0
            })

        ds.append({
            "ma_don_hang": f"DH{i:03d}",
            "ma_khach_hang": random.choice(ds_kh)["ma_khach_hang"],
            "khoang_cach": round(random.uniform(1.0, 30.0), 1),
            "danh_sach_san_pham": danh_sach_san_pham_don,
            "ma_nhan_vien": ma_nv,
            "trang_thai": tt_hien_tai,
            "ngay_tao": ngay_tao.isoformat(timespec='seconds'),
            "lich_su": lich_su
        })
    return ds

def tao_mat_khau_ngau_nhien():
    print("---------------------- SINH MẬT KHẨU MẠNH NGẪU NHIÊN ------------------------------")
    try:
        length = random.randint(8,26)
        if length < 8  or length > 26 :
            raise ValueError("[!] Lỗi : độ dài của mật khẩu tối thiểu là 8 và tối đa là 26 ký tự")
    except ValueError:
        raise ValueError("[!] Lỗi : vui lòng nhập mật khẩu")
    ky_tu_dac_biet = ['!','@','#','$','%','^','&','*','(',')','-','+','{','}']
    ky_tu_chu_cai_viet_hoa = string.ascii_uppercase
    ky_tu_chu_cai_thuong = string.ascii_lowercase
    ky_tu_chu_so = string.digits

    upper = random.choice(ky_tu_chu_cai_viet_hoa)
    lower = random.choice(ky_tu_chu_cai_thuong)
    digit = random.choice(ky_tu_chu_so)
    special = random.choice(ky_tu_dac_biet)

    all_char = string.ascii_letters + string.digits + ''.join(ky_tu_dac_biet)
    cac_ky_tu_con_lai = [random.choice(all_char) for _ in range(length-4)]

    pwd = [upper,lower,digit,special] + cac_ky_tu_con_lai
    random.shuffle(pwd)
    pwd =''.join(pwd)
    print(f"-> Mật khẩu được sinh ra ngẫu nhiên là :{pwd}")
    return pwd



def tao_tai_khoan_ngau_nhien(so_luong =10 ):
    ds = []
    ten_da_dung = set()
    if so_luong > len(TEN_LIST) : 
        raise ValueError("[!] Lỗi : số lượng lơn hơn số lượng tên trong dữ liệu ngẫu nhiên , tên dữ liệu ngẫu nhiên chỉ có 21 cái tên thôi")
    while len(ds) < so_luong:
        ten_tai_khoan = random.choice(TEN_LIST)
        if ten_tai_khoan in ten_da_dung :
            continue
        ten_da_dung.add(ten_tai_khoan)
        mat_khau = tao_mat_khau_ngau_nhien()
        quyen_truy_cap = random.choice([QuyenTruyCap.NHAN_VIEN]*9+[QuyenTruyCap.ADMIN]*1)
        ds.append(TaiKhoan(ten_tai_khoan,mat_khau,quyen_truy_cap,da_bam=True).to_dict())
    return ds



def tao_du_lieu_mau(thu_muc="du_lieu_ngau_nhien")->str:
    os.makedirs(thu_muc, exist_ok=True)

    if os.path.exists(f"{thu_muc}/tai_khoan.json"):
        return "[*] Dữ liệu mẫu đã tồn tại. Bỏ qua tạo mới để giữ nguyên các thay đổi (ví dụ: mật khẩu)."
        
    
    kh_data_sample = tao_khach_hang_ngau_nhien(50)
    nv_data_sample = tao_nhan_vien_ngau_nhien(15)
    sp_data_sample = tao_san_pham_ngau_nhien(50)
    dh_data_sample = tao_don_hang_ngau_nhien(50, kh_data_sample, sp_data_sample, nv_data_sample)
    tk_data_sample = tao_tai_khoan_ngau_nhien(10)

    with open(f"{thu_muc}/khach_hang.json", "w", encoding="utf-8") as f:
        json.dump(kh_data_sample, f, ensure_ascii=False, indent=4)
    with open(f"{thu_muc}/san_pham.json", "w", encoding="utf-8") as f:
        json.dump(sp_data_sample, f, ensure_ascii=False, indent=4)
    with open(f"{thu_muc}/nhan_vien.json", "w", encoding="utf-8") as f:
        json.dump(nv_data_sample, f, ensure_ascii=False, indent=4)
    with open(f"{thu_muc}/don_hang.json", "w", encoding="utf-8") as f:
        json.dump(dh_data_sample, f, ensure_ascii=False, indent=4)
    with open(f"{thu_muc}/tai_khoan.json","w",encoding = "utf-8") as f:
        json.dump(tk_data_sample,f,ensure_ascii=False, indent=4)
    return "Đã khởi tạo thành công môi trường dữ liệu ảo mới."



