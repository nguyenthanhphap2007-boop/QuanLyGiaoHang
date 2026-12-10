"""
Các hằng số và hàm bổ trợ chung cho toàn bộ dự án
"""
from datetime import datetime
import re
import hashlib
import hmac
import os
import json
import requests
import tkinter as tk
from tkinter import ttk
# ================= CÁC HẰNG SỐ =================
PHI_MOI_KG   = 5_000
PHI_MOI_KM   = 2_000
PHI_DE_VO    = 25_000
TY_LE_BAO_HIEM = 0.05

TEN_DAC_TINH = {
    "DacTinhDeVo": "Dễ vỡ",
    "DacTinhGiaTriCao": "Giá trị cao",
}

# ================= DANH SÁCH DỮ LIỆU ĐỂ RANDOM =================
HO_LIST = ["Nguyễn","Lê","Trần","Phạm","Lý","Hoàng","Huỳnh","Phan","Vũ","Võ"]
TEN_DEM_LIST = ["Ái","An","Bảo","Hải","Linh","Khánh","Như","Nhã","Minh","Phương","Ngọc","Vân","Thảo","Nhã","Đức","Hữu","Quang","Thiện","Nguyên","Phong","Tuấn","Duy","Hoàng"]
TEN_LIST = ["Anh","Bách","Chiến","Dũng","Khánh","Hải","Khôi","Long","Văn","Nam","Tuấn","Toàn","Ngữ","Pháp","Hòa","Quân","Phúc","Đức","Hiền","Kiên","Kiệt"]
DIA_CHI_LIST = ["Thành phố Hà Nội","Thành phố Hồ Chí Minh","Thành phố Đà Nẵng","Thành phố Cần Thơ","Tỉnh Khánh Hòa","Tỉnh Bà Rịa - Vũng Tàu","Tỉnh Cà Mau","Thành phố Hải Phòng","Tỉnh Đồng Nai","Tỉnh Bình Dương","Tỉnh Quảng Trị","Tỉnh Sơn La","Tỉnh Tây Ninh","Tỉnh Thái Nguyên","Tỉnh Thanh Hóa","Tỉnh Tuyên Quang"]
SAN_PHAM_NAME_LIST = ["Laptop", "Điện thoại", "Tivi", "Bàn phím", "Chuột", "Tai nghe", "Balo", "Sách", "Đồng hồ", "Giày"]

# ======================================================================
#  CẤU HÌNH TIỀN TỐ MÃ TỰ SINH 
# ======================================================================
TIEN_TO_DON_HANG = "DH"
TIEN_TO_KHACH_HANG = "KH"
TIEN_TO_SAN_PHAM = "SP"
TIEN_TO_NHAN_VIEN = "NV"

# Bảng màu chung
MAU_NEN = "#f1f5f9"
MAU_CHINH = "#2563eb"
MAU_CHINH_DAM = "#1d4ed8"
MAU_CHU = "#1e293b"
MAU_NGUY_HIEM = "#dc2626"
MAU_NGUY_HIEM_DAM = "#b91c1c"

GIOI_HAN_DON_MAC_DINH = 5   # giới hạn đơn giao mặc định của nhân viên mới đăng ký



# ================= CÁC HÀM TIỆN ÍCH DÙNG CHUNG =================
def ChuanHoaTen(ten_khach_hang:str)->str:
    danh_sach_tu = ten_khach_hang.split() # dung de tach cac tu 

    danh_sach_moi=[] # tao mot danh sach chua cac tu chuan hoa

    for tu in danh_sach_tu:
        tu_chuan_hoa= tu.capitalize() # chuan hoa cac tu
        danh_sach_moi.append(tu_chuan_hoa)

    ket_qua = ' '.join(danh_sach_moi) # chuoi moi sau khi chuan hoa ghep lai voi nhau qua ' '

    return ket_qua;

def is_valid_name_isalpha(name: str) -> bool:
    name_clean = name.strip()
    if not name_clean:
        return False  # Chuỗi rỗng hoặc chỉ có khoảng trắng
    
    # Loại bỏ tất cả khoảng trắng, kiểm tra phần còn lại
    name_without_spaces = name_clean.replace(" ", "")
    
    return name_without_spaces.isalpha()
# ham nhap ho ten bo tro cho bai 1
def NhapMotChuoi()->str:
    while True:
        try :
            string = input("Nhap ho ten :").strip()
            if is_valid_name_isalpha(string):
                return string
            print("Vui long nhap ten la chuoi!!!")
        except ValueError:
            print("Nhap ten khong hop le !!!!")

def dinh_dang_tien(so_tien: float) -> str:
    return f"{so_tien:,.0f} đ"          # 350000.0 -> 350,000 đ

def dinh_dang_thoi_gian(thoi_gian) -> str:
    return thoi_gian.strftime("%d/%m/%Y %H:%M")   # 2026-10-18T08:30:00 -> 18/10/2026 08:30

def la_mat_khau_hop_le(mat_khau:str)->bool:
    mat_khau = mat_khau.strip()
    if mat_khau == "":
        raise ValueError("[!] Lỗi : mật khẩu không được để trống")
        
    if len(mat_khau) < 8 or len(mat_khau) > 26 :
        raise ValueError("[!] Lỗi : mật khẩu phải có độ dài tối thiểu là 8 ký tự và tối đa là 26 ký tự")
        
    if re.search(r"\s",mat_khau):
        raise ValueError("[!] Lỗi : mật khẩu không được chứa khoảng trắng")
        
    if ":" in mat_khau :
        raise ValueError("[!] Lỗi : mật khẩu không được chứa dấu 2 chấm")
        
    if mat_khau.startswith("."):
        raise ValueError("[!] Lỗi : mật khẩu không được bắt đầu bằng dấu '.'")
        
    if not re.search(r"[a-z]",mat_khau):
        raise ValueError("[!] Lỗi : mật khẩu phải chứa ít nhất một chữ cái viết thường")   
        
    if not re.search(r"[A-Z]",mat_khau):
        raise ValueError("[!] Lỗi : mật khẩu phải chứa ít nhất một ký tự viết hoa")
       
    if not re.search(r"[!@#$%^&*(){}_\-+|.]",mat_khau):
        raise ValueError("[!] Lỗi : mật khẩu phải chứa ít nhất một ký tự đặc biệt")
        
    return True
     
def tao_hash_mat_khau(mat_khau:str)->str:
    mat_khau = mat_khau.strip()   # cùng quy tắc với la_mat_khau_hop_le và kiem_tra_mat_khau
    salt = os.urandom(16).hex()
    ma_hash = salt+mat_khau
    ma_hash = hashlib.sha256(ma_hash.encode("utf-8")).hexdigest()
    return f"{salt}${ma_hash}"

def kiem_tra_mat_khau(mat_khau_nhap:str,chuoi_hash_luu_tru:str)->bool:
    # chuỗi lưu trữ sai định dạng (không phải salt$hash) thì coi như không khớp, không để chương trình văng lỗi
    try:
        salt,ma_hash_goc = chuoi_hash_luu_tru.split('$')
    except ValueError:
        return False
    ma_hash_moi = hashlib.sha256((salt+mat_khau_nhap.strip()).encode("utf-8")).hexdigest()
    return hmac.compare_digest(ma_hash_moi,ma_hash_goc)   # so sánh hằng thời gian

def lay_danh_sach_tinh_thanh()->list[str] :
    file_cache = "du_lieu_goc/tinh_thanh.json"

    # Nếu đã có rồi thì lấy đọc luôn khỏi phải lên lấy APT
    if os.path.exists(file_cache):
        try:
            with open(file_cache,"r",encoding="utf-8") as file:
                return json.load(file)
        except ValueError:
            pass 

    # Gọi API để lấy danh sách các tỉnh thành 
    try:
        phan_hoi = requests.get("https://provinces.open-api.vn/api/p/", timeout=5)
        phan_hoi.raise_for_status() # báo lỗi nếu server trả về mã lỗi 
        du_lieu_api = phan_hoi.json()

        # lấy tên tỉnh thành từ trường "name"
        ds_tinh = [tinh["name"] for tinh in du_lieu_api]

        # lưu vào file cache để lần sau mở không cần mạng
        os.makedirs("du_lieu_goc",exist_ok=True)
        with open(file_cache,"w",encoding="utf-8") as file:
            json.dump(ds_tinh,file,ensure_ascii=False,indent=4)
        return ds_tinh 
    except Exception :
        return DIA_CHI_LIST # Trả về nếu như mất mạng hoặc là API sập để đề phòng 

def sinh_ma_tiep_theo(danh_sach_ma, tien_to, do_dai_toi_thieu=2):
    """Sinh mã kế tiếp, ví dụ đang có NV01..NV09 -> trả về NV10.
    Luôn lớn hơn mã lớn nhất hiện có nên không bao giờ trùng."""
    mau = re.compile(rf"^{re.escape(tien_to)}(\d+)$", re.IGNORECASE)
    so_lon_nhat, do_dai = 0, do_dai_toi_thieu
    for ma in danh_sach_ma:
        kq = mau.match(str(ma).strip())
        if kq:
            so_lon_nhat = max(so_lon_nhat, int(kq.group(1)))
            do_dai = max(do_dai, len(kq.group(1)))
    return f"{tien_to}{so_lon_nhat + 1:0{do_dai}d}"


def kiem_tra_so_dien_thoai(sdt):
    """SĐT di động Việt Nam: 10 chữ số, bắt đầu bằng 03/05/07/08/09 (backend yêu cầu dạng 0xxxxxxxxx)."""
    return re.fullmatch(r"0[35789]\d{8}", sdt.strip()) is not None


def dinh_dang_so(gia_tri):
    """Hiển thị trên bảng: 15000.0 -> '15,000' ; 2.5 -> '2.5'."""
    try:
        so = float(gia_tri)
    except (TypeError, ValueError):
        return str(gia_tri)
    return f"{int(so):,}" if so == int(so) else f"{so:,}"


def dinh_dang_so_tho(gia_tri):
    """Đưa vào ô nhập: 15000.0 -> '15000' ; 2.5 -> '2.5' (không dấu phẩy để còn đọc lại được)."""
    so = float(gia_tri)
    return str(int(so)) if so == int(so) else str(so)


def dat_gia_tri_entry(entry, gia_tri, chi_doc=False):
    """Gán giá trị cho Entry (kể cả khi Entry đang readonly)."""
    entry.config(state="normal")
    entry.delete(0, tk.END)
    entry.insert(0, gia_tri)
    if chi_doc:
        entry.config(state="readonly")


def ap_dung_giao_dien(cua_so):
    """Thiết lập theme + màu sắc cho toàn bộ ứng dụng."""
    style = ttk.Style(cua_so)
    try:
        style.theme_use("clam")
    except tk.TclError:
        pass
    cua_so.configure(bg=MAU_NEN)

    style.configure(".", background=MAU_NEN, foreground=MAU_CHU, font=("Segoe UI", 10))
    style.configure("TFrame", background=MAU_NEN)
    style.configure("TLabel", background=MAU_NEN, foreground=MAU_CHU)
    style.configure("TCheckbutton", background=MAU_NEN)
    style.configure("TLabelframe", background=MAU_NEN, bordercolor="#cbd5e1")
    style.configure("TLabelframe.Label", background=MAU_NEN, foreground=MAU_CHINH,
                    font=("Segoe UI", 10, "bold"))
    style.configure("TEntry", padding=5, fieldbackground="white")
    style.map("TEntry", fieldbackground=[("readonly", "#e2e8f0")])
    style.configure("TCombobox", padding=5)

    # Nút
    style.configure("TButton", padding=(14, 7), font=("Segoe UI", 10),
                    background="#e2e8f0", bordercolor="#cbd5e1")
    style.map("TButton", background=[("active", "#cbd5e1")])
    style.configure("Accent.TButton", background=MAU_CHINH, foreground="white",
                    font=("Segoe UI", 10, "bold"), bordercolor=MAU_CHINH)
    style.map("Accent.TButton",
              background=[("disabled", "#94a3b8"), ("active", MAU_CHINH_DAM)],
              foreground=[("disabled", "white")])
    style.configure("Danger.TButton", background=MAU_NGUY_HIEM, foreground="white",
                    font=("Segoe UI", 10, "bold"), bordercolor=MAU_NGUY_HIEM)
    style.map("Danger.TButton", background=[("active", MAU_NGUY_HIEM_DAM)])

    # Tab
    style.configure("TNotebook", background=MAU_NEN, borderwidth=0)
    style.configure("TNotebook.Tab", padding=(18, 9), font=("Segoe UI", 10, "bold"),
                    background="#e2e8f0")
    style.map("TNotebook.Tab", background=[("selected", "white")],
              foreground=[("selected", MAU_CHINH)])

    # Bảng
    style.configure("Treeview", rowheight=28, background="white", fieldbackground="white",
                    font=("Segoe UI", 10), bordercolor="#cbd5e1")
    style.configure("Treeview.Heading", background=MAU_CHINH, foreground="white",
                    font=("Segoe UI", 10, "bold"), padding=7, relief="flat")
    style.map("Treeview.Heading", background=[("active", MAU_CHINH_DAM)])
    style.map("Treeview", background=[("selected", "#bfdbfe")],
              foreground=[("selected", MAU_CHU)])

    # Thẻ (card) trắng cho màn hình đăng nhập
    style.configure("Card.TFrame", background="white", relief="solid", borderwidth=1,
                    bordercolor="#cbd5e1")
    style.configure("Card.TLabel", background="white")
    style.configure("Card.TCheckbutton", background="white")
    style.configure("CardTitle.TLabel", background="white", foreground=MAU_CHINH,
                    font=("Segoe UI", 22, "bold"))
    style.configure("CardSub.TLabel", background="white", foreground="#64748b",
                    font=("Segoe UI", 10))
    style.configure("Loi.TLabel", background="white", foreground=MAU_NGUY_HIEM,
                    font=("Segoe UI", 10, "italic"))






