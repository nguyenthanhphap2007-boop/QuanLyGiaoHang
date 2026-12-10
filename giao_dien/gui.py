import sys
import os

# Thêm thư mục gốc vào đường dẫn tìm kiếm của Python
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
THU_MUC_DU_AN = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))


import tkinter as tk
from tkinter import ttk, messagebox
from nghiep_vu.quan_ly import HeThongQuanLy
from thuc_the.entities import (ChiTietDonHang,DonHang,TrangThai,KhachHang,SanPham,
                               NhanVienGiaoHang,DacTinhDeVo,DacTinhGiaTriCao,QuyenTruyCap,CHUYEN_HOP_LE,TaiKhoan)
from cau_hinh import (lay_danh_sach_tinh_thanh,sinh_ma_tiep_theo,kiem_tra_so_dien_thoai,
                      dinh_dang_so,dinh_dang_so_tho,dat_gia_tri_entry,ap_dung_giao_dien,
                      TIEN_TO_DON_HANG,TIEN_TO_KHACH_HANG,TIEN_TO_SAN_PHAM,TIEN_TO_NHAN_VIEN,
                      GIOI_HAN_DON_MAC_DINH,MAU_CHINH,MAU_CHINH_DAM,MAU_CHU,dinh_dang_so)




class HopThoaiDangKy(tk.Toplevel):
    """Cửa sổ đăng ký tài khoản mới (luôn tạo quyền Nhân viên)."""

    def __init__(self, cha, he_thong, sau_khi_dang_ky=None):
        super().__init__(cha)
        self.he_thong = he_thong
        self.sau_khi_dang_ky = sau_khi_dang_ky
        self.title("Đăng ký tài khoản")
        self.resizable(False, False)
        self.transient(cha.winfo_toplevel())
        self.configure(bg=cha.winfo_toplevel().cget("bg"))

        the = ttk.Frame(self, style="Card.TFrame", padding=(40, 30))
        the.pack(padx=20, pady=20)

        ttk.Label(the, text="ĐĂNG KÝ TÀI KHOẢN", style="CardTitle.TLabel").grid(
            row=0, column=0, columnspan=2, pady=(0, 20))

        font_nhan = ("Segoe UI", 11)
        font_o = ("Segoe UI", 12)

        ttk.Label(the, text="Tên đăng nhập", style="Card.TLabel", font=font_nhan,
                  width=18, anchor="w").grid(row=1, column=0, sticky="w", pady=8)
        self.o_ten = ttk.Entry(the, width=28, font=font_o)
        self.o_ten.grid(row=1, column=1, pady=8)

        ttk.Label(the, text="Mật khẩu", style="Card.TLabel", font=font_nhan,
                  width=18, anchor="w").grid(row=2, column=0, sticky="w", pady=8)
        self.o_mat_khau = ttk.Entry(the, width=28, font=font_o, show="*")
        self.o_mat_khau.grid(row=2, column=1, pady=8)

        ttk.Label(the, text="Nhập lại mật khẩu", style="Card.TLabel", font=font_nhan,
                  width=18, anchor="w").grid(row=3, column=0, sticky="w", pady=8)
        self.o_nhap_lai = ttk.Entry(the, width=28, font=font_o, show="*")
        self.o_nhap_lai.grid(row=3, column=1, pady=8)

        self.var_hien = tk.BooleanVar(value=False)
        ttk.Checkbutton(the, text="Hiển thị mật khẩu", style="Card.TCheckbutton",
                        variable=self.var_hien, command=self.chuyen_hien).grid(
            row=4, column=1, sticky="w")

        ttk.Label(the, text="Mật khẩu: 8-26 ký tự, có chữ hoa, chữ thường, ký tự đặc biệt "
                            "(!@#$%^&*(){}_-+|.), không chứa khoảng trắng hoặc dấu ':'",
                  style="CardSub.TLabel", wraplength=420, justify="left").grid(
            row=5, column=0, columnspan=2, pady=(10, 0), sticky="w")

        khung_nut = ttk.Frame(the, style="Card.TFrame")
        khung_nut.grid(row=6, column=0, columnspan=2, pady=(20, 0))
        ttk.Button(khung_nut, text="Đăng ký", width=14, style="Accent.TButton",
                   command=self.xu_ly_dang_ky).pack(side="left", padx=8)
        ttk.Button(khung_nut, text="Hủy", width=14, command=self.destroy).pack(side="left", padx=8)

        for o in (self.o_ten, self.o_mat_khau, self.o_nhap_lai):
            o.bind("<Return>", lambda e: self.xu_ly_dang_ky())
        self.bind("<Escape>", lambda e: self.destroy())

        # canh giữa cửa sổ đăng ký so với cửa sổ chính
        self.update_idletasks()
        top = cha.winfo_toplevel()
        x = top.winfo_rootx() + (top.winfo_width() - self.winfo_width()) // 2
        y = top.winfo_rooty() + (top.winfo_height() - self.winfo_height()) // 2
        self.geometry(f"+{max(x, 0)}+{max(y, 0)}")
        self.grab_set()
        self.o_ten.focus_set()

    def chuyen_hien(self):
        kieu = "" if self.var_hien.get() else "*"
        self.o_mat_khau.config(show=kieu)
        self.o_nhap_lai.config(show=kieu)

    def xu_ly_dang_ky(self):
        ten = self.o_ten.get().strip()
        mat_khau = self.o_mat_khau.get()
        nhap_lai = self.o_nhap_lai.get()

        if not ten or not mat_khau or not nhap_lai:
            messagebox.showwarning("Cảnh báo", "Vui lòng nhập đầy đủ thông tin!", parent=self)
            return
        if mat_khau != nhap_lai:
            messagebox.showwarning("Cảnh báo", "Mật khẩu nhập lại không khớp!", parent=self)
            return
        try:
            # Đăng ký công khai chỉ được tạo quyền Nhân viên, không tự cấp quyền Quản trị viên
            tai_khoan = TaiKhoan(ten, mat_khau, QuyenTruyCap.NHAN_VIEN)
            self.he_thong.them_tai_khoan(tai_khoan)          # lưu vào tai_khoan_out.json
            try:
                # đồng thời thêm vào danh sách nhân viên (nhan_vien_out.json)
                ma_nv = sinh_ma_tiep_theo(
                    [n.ma_nhan_vien for n in self.he_thong.danh_sach_nhan_vien], TIEN_TO_NHAN_VIEN)
                self.he_thong.them_nhan_vien(
                    NhanVienGiaoHang(ma_nv, ten, 0, GIOI_HAN_DON_MAC_DINH))
            except Exception:
                self.he_thong.xoa_tai_khoan(ten)             # lỗi giữa chừng -> hoàn tác tài khoản
                raise
        except ValueError as e:
            messagebox.showerror("Đăng ký thất bại", str(e), parent=self)
            return

        messagebox.showinfo("Thành công",
                            f"Đã tạo tài khoản '{ten}' (mã nhân viên {ma_nv}). Bạn có thể đăng nhập ngay.",
                            parent=self)
        if self.sau_khi_dang_ky:
            self.sau_khi_dang_ky(ten)
        self.destroy()


class KhungDangNhap(ttk.Frame):
    SO_LAN_THU_TOI_DA = 3      # được nhập sai tối đa 3 lần
    THOI_GIAN_KHOA = 30        # sai đủ 3 lần thì khóa đăng nhập (giây)

    def __init__(self, cha, bo_dieu_khien):
        super().__init__(cha)
        self.bo_dieu_khien = bo_dieu_khien
        self.so_lan_sai = 0
        self.giay_con_lai = 0
        self.var_hien_mat_khau = tk.BooleanVar(value=False)

        khung_ngoai = ttk.Frame(self)
        khung_ngoai.pack(expand=True)  # canh giữa cả màn hình

        the = ttk.Frame(khung_ngoai, style="Card.TFrame", padding=(45, 35))
        the.pack()

        ttk.Label(the, text="ĐĂNG NHẬP HỆ THỐNG", style="CardTitle.TLabel").grid(
            row=0, column=0, columnspan=2, pady=(0, 4))
        ttk.Label(the, text="Hệ thống quản lý giao hàng nội bộ", style="CardSub.TLabel").grid(
            row=1, column=0, columnspan=2, pady=(0, 25))

        # Hai hàng nhập liệu dùng cùng cỡ chữ, cùng độ rộng nhãn và ô nhập
        font_nhan = ("Segoe UI", 11)
        font_o = ("Segoe UI", 12)

        ttk.Label(the, text="Tên đăng nhập", style="Card.TLabel", font=font_nhan,
                  width=14, anchor="w").grid(row=2, column=0, sticky="w", pady=10)
        self.o_dang_nhap = ttk.Entry(the, width=28, font=font_o)
        self.o_dang_nhap.grid(row=2, column=1, sticky="ew", pady=10)

        ttk.Label(the, text="Mật khẩu", style="Card.TLabel", font=font_nhan,
                  width=14, anchor="w").grid(row=3, column=0, sticky="w", pady=10)
        self.o_mat_khau = ttk.Entry(the, width=28, font=font_o, show="*")
        self.o_mat_khau.grid(row=3, column=1, sticky="ew", pady=10)

        # Hiện / ẩn mật khẩu
        ttk.Checkbutton(the, text="Hiển thị mật khẩu", style="Card.TCheckbutton",
                        variable=self.var_hien_mat_khau,
                        command=self.chuyen_hien_mat_khau).grid(row=4, column=1, sticky="w")

        # Dòng thông báo số lần còn lại / đang khóa
        self.label_thong_bao = ttk.Label(the, text="", style="Loi.TLabel")
        self.label_thong_bao.grid(row=5, column=0, columnspan=2, pady=(12, 0))

        # Hai nút nằm cùng một khung, khung này tự canh giữa theo cả 2 cột
        khung_nut = ttk.Frame(the, style="Card.TFrame")
        khung_nut.grid(row=6, column=0, columnspan=2, pady=(18, 0))
        self.nut_dang_nhap = ttk.Button(khung_nut, text="Đăng nhập", width=14,
                                        style="Accent.TButton", command=self.xy_ly_dang_nhap)
        self.nut_dang_nhap.pack(side="left", padx=8)
        ttk.Button(khung_nut, text="Đăng ký", width=14,
                   command=self.mo_dang_ky).pack(side="left", padx=8)
        ttk.Button(khung_nut, text="Thoát", width=14,
                   command=self.bo_dieu_khien.cua_so_chinh.destroy).pack(side="left", padx=8)

        # Nhấn Enter để đăng nhập
        self.o_dang_nhap.bind("<Return>", lambda e: self.xy_ly_dang_nhap())
        self.o_mat_khau.bind("<Return>", lambda e: self.xy_ly_dang_nhap())
        self.o_dang_nhap.focus_set()

    # ---------- đăng ký ----------
    def mo_dang_ky(self):
        def dien_ten(ten):
            if str(self.o_dang_nhap.cget("state")) == "normal":
                self.o_dang_nhap.delete(0, tk.END)
                self.o_dang_nhap.insert(0, ten)
                self.o_mat_khau.focus_set()
        HopThoaiDangKy(self, self.bo_dieu_khien.he_thong, dien_ten)

    # ---------- hiện / ẩn mật khẩu ----------
    def chuyen_hien_mat_khau(self):
        self.o_mat_khau.config(show="" if self.var_hien_mat_khau.get() else "*")

    # ---------- đăng nhập ----------
    def xy_ly_dang_nhap(self):
        if self.giay_con_lai > 0:      # đang bị khóa
            return

        tai_khoan_dang_nhap = self.o_dang_nhap.get().strip()
        mat_khau_dang_nhap = self.o_mat_khau.get()

        if not tai_khoan_dang_nhap or not mat_khau_dang_nhap:
            messagebox.showwarning("Cảnh báo", "Vui lòng nhập đầy đủ tên và mật khẩu!")
            return

        loi = "Sai tên đăng nhập hoặc mật khẩu!"
        tai_khoan = None
        try:
            tai_khoan = self.bo_dieu_khien.he_thong.dang_nhap(tai_khoan_dang_nhap, mat_khau_dang_nhap)
        except ValueError:
            pass   # backend trả thông báo có chứa cả mật khẩu đã nhập nên dùng thông báo chung
        except Exception as e:
            loi = str(e) or loi

        if tai_khoan:
            self.so_lan_sai = 0
            # Gọi hàm chuyển màn hình bên GiaoDienChinh, truyền tài khoản vào
            self.bo_dieu_khien.chuyen_sang_man_hinh_chinh(tai_khoan)
            return

        # ---- đăng nhập thất bại ----
        self.so_lan_sai += 1
        con_lai = self.SO_LAN_THU_TOI_DA - self.so_lan_sai
        self.o_mat_khau.delete(0, tk.END)

        if con_lai > 0:
            self.label_thong_bao.config(text=f"Bạn còn {con_lai} lần thử")
            messagebox.showerror("Đăng nhập thất bại", f"{loi}\nBạn còn {con_lai} lần thử.")
        else:
            messagebox.showerror(
                "Đăng nhập thất bại",
                f"{loi}\nBạn đã nhập sai {self.SO_LAN_THU_TOI_DA} lần. "
                f"Chức năng đăng nhập bị khóa {self.THOI_GIAN_KHOA} giây.")
            self.khoa_dang_nhap()

    def khoa_dang_nhap(self):
        self.giay_con_lai = self.THOI_GIAN_KHOA
        self.o_dang_nhap.config(state="disabled")
        self.o_mat_khau.config(state="disabled")
        self.nut_dang_nhap.config(state="disabled")
        self.dem_nguoc()

    def dem_nguoc(self):
        if not self.winfo_exists():
            return
        if self.giay_con_lai > 0:
            self.label_thong_bao.config(text=f"Đã nhập sai quá {self.SO_LAN_THU_TOI_DA} lần. "
                                             f"Thử lại sau {self.giay_con_lai} giây")
            self.giay_con_lai -= 1
            self.after(1000, self.dem_nguoc)
        else:
            self.so_lan_sai = 0
            self.label_thong_bao.config(text="")
            self.o_dang_nhap.config(state="normal")
            self.o_mat_khau.config(state="normal")
            self.nut_dang_nhap.config(state="normal")
            self.o_dang_nhap.focus_set()


class KhungManHinhChinh(ttk.Frame):
    def __init__(self,cha,bo_dieu_khien,tai_khoan):
        super().__init__(cha)
        self.bo_dieu_khien = bo_dieu_khien
        self.tai_khoan = tai_khoan 
        self.gio_hang = []
        

        #---- PHẦN HEADER ---- 
        khung_header = ttk.Frame(self)
        khung_header.pack(fill="x",padx=10,pady=10)
        ttk.Label(khung_header,text=f"Xin chào: {self.tai_khoan.ten_dang_nhap}({self.tai_khoan.quyen_truy_cap.value})",font = ("Arial",16,"bold")).pack(side = "left")
        ttk.Button(khung_header,text="Đăng xuất",command=self.dang_xuat,style="Danger.TButton").pack(side="right")

        # --- Tạo bảng notebook và các tab nằm trong frame
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(expand=True,fill="both",padx=10,pady=10)

        self.tab_don_hang = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_don_hang,text="Quản lý đơn hàng")

        self.tab_khach_hang = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_khach_hang,text="Quản lý khách hàng")

        self.tab_san_pham = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_san_pham,text ="Quản lý sản phẩm")

        self.tab_nhan_vien= ttk.Frame(self.notebook)
        self.notebook.add(self.tab_nhan_vien,text="Quản lý nhân viên")

        self.tab_thong_ke = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_thong_ke,text="Thông kê doanh thu")
        self.notebook.bind("<<NotebookTabChanged>>",self.xu_ly_chuyen_tab_thong_ke)



        # gọi hàm tạo bảng đơn hàng
        self.tao_bang_don_hang()
        #gọi hàm nạp dữ liệu vào bảng
        self.tai_du_lieu_len_bang() 
        self.tao_bang_khach_hang()
        self.tao_bang_san_pham()
        self.tao_bang_nhan_vien()
        self.tao_tab_thong_ke()
        self.ap_dung_phan_quyen()


    def tao_bang_don_hang(self):
        cot = ("ma_dh","ten_kh","nhan_vien","trang_thai","ngay_tao")
        self.ban_don_hang = ttk.Treeview(self.tab_don_hang,columns =cot,show="headings",height=8)
        # phần hiển thị tên header 
        self.ban_don_hang.heading("ma_dh",text = "Mã đơn hàng",anchor="center")
        self.ban_don_hang.heading("ten_kh",text = "Khách hàng",anchor="center")
        self.ban_don_hang.heading("nhan_vien",text = "Nhân Viên Giao",anchor="center")
        self.ban_don_hang.heading("trang_thai",text = "Trạng thái",anchor="center")
        self.ban_don_hang.heading("ngay_tao",text = "Ngày tạo",anchor="center")
        # phần chỉnh sửa dài rộng các cột
        self.ban_don_hang.column("ma_dh",width=80,anchor="center")
        self.ban_don_hang.column("ten_kh",width=150,anchor="center")
        self.ban_don_hang.column("nhan_vien",width=150,anchor="center")
        self.ban_don_hang.column("trang_thai",width=120,anchor="center")
        self.ban_don_hang.column("ngay_tao",width=120,anchor="center")

        # chỉnh sửa vị trí của tab báng đơn hàng
        self.ban_don_hang.pack(fill="both",expand=True,padx=5,pady=5)

        self.ban_don_hang.bind("<<TreeviewSelect>>",self.chon_don_hang)

        # Khu vực nhập liệu 
        # Tạo form nhập dữ liệu 
        # Tạo một khung viền để nhóm các ô nhập liệu lại với nhau 
        khung_nhap_lieu = ttk.Labelframe(self.tab_don_hang,text="Thêm đơn hàng mới")
        khung_nhap_lieu.pack(fill="x",padx=5,pady=10)

        # ---- PHẦN THÔNG TIN CHUNG ---
        khung_thong_tin = ttk.Labelframe(khung_nhap_lieu,text="Thông tin đơn hàng")
        khung_thong_tin.grid(row=0,column=0,sticky="nsew",padx=5)

        ttk.Label(khung_thong_tin,text ="Mã đơn (tự sinh) :").grid(row=0,column=0,padx=5,pady=5)
        self.entry_ma_don = ttk.Entry(khung_thong_tin,width=15)
        self.entry_ma_don.grid(row=0,column=1,padx=5,pady=5)

        ttk.Label(khung_thong_tin,text ="Khách hàng : ").grid(row=0,column=2,padx=5,pady=5)
        self.cb_khach_hang = ttk.Combobox(khung_thong_tin,width=25,state="readonly")
        self.cb_khach_hang.grid(row=0,column=3,padx=5,pady=5)

        ttk.Label(khung_thong_tin,text="Nhân viên : ").grid(row=0,column=4,padx=5,pady=5)
        self.cb_nhan_vien = ttk.Combobox(khung_thong_tin,width=25,state="readonly")
        self.cb_nhan_vien.grid(row=0,column=5,padx=5,pady=5)

        ttk.Label(khung_thong_tin,text="Khoảng cách (km): ").grid(row=1,column=0,padx=5,pady=5)
        self.entry_khoang_cach = ttk.Entry(khung_thong_tin,width=15)
        self.entry_khoang_cach.grid(row=1,column=1,padx=5,pady=5)

        # đơn đang được chọn trong bảng (None = đang lập đơn mới)
        self.don_hang_dang_chon = None
        ttk.Label(khung_thong_tin,text="Chuyển trạng thái : ").grid(row=1,column=2,padx=5,pady=5)
        self.cb_trang_thai = ttk.Combobox(khung_thong_tin,width=25,state="readonly")
        self.cb_trang_thai.grid(row=1,column=3,padx=5,pady=5)
        ttk.Button(khung_thong_tin,text="Cập nhật trạng thái",
                   command=self.cap_nhat_trang_thai_don_hang).grid(row=1,column=4,columnspan=2,padx=5,pady=5,sticky="w")

        # --- PHẦN B : GIỎ HÀNG ----- 
        khung_gio_hang = ttk.Labelframe(khung_nhap_lieu,text = "Chi tiết sản phẩm")
        khung_gio_hang.grid(row=1,column=0,sticky="nsew",padx=10)

        # ô chọn sản phầm và số lượng
        ttk.Label(khung_gio_hang,text="Sản phẩm : ").grid(row=0,column=0,padx=5,pady=5)
        self.cb_san_pham = ttk.Combobox(khung_gio_hang,width=25,state="readonly")
        self.cb_san_pham.grid(row=0,column=1,padx=5,pady=5)

        ttk.Label(khung_gio_hang,text="Số lượng : ").grid(row=0,column=2,padx=5,pady=5)
        self.entry_so_luong = ttk.Entry(khung_gio_hang,width=15)
        self.entry_so_luong.grid(row=0,column=3,padx=5,pady=5)

        nut_them_sp = ttk.Button(khung_gio_hang,text = "Thêm vào giỏ",command=self.them_gio_hang)
        nut_them_sp.grid(row=0,column=4,padx=5,pady=5)
        nut_xoa_dong = ttk.Button(khung_gio_hang,text="Xóa dòng đã chọn",command=self.xoa_dong_gio_hang)
        nut_xoa_dong.grid(row=0,column=5,padx=5,pady=5)

        # Bảng nhỏ hiển thị các sản phầm đã chọn 
        cot_gio = ("ma_sp","ten_sp","so_luong","thanh_tien")
        self.bang_gio_hang = ttk.Treeview(khung_gio_hang,columns=cot_gio,show="headings",height=4)
        self.bang_gio_hang.heading("ma_sp",text = "Mã sản phầm",anchor="center")
        self.bang_gio_hang.heading("ten_sp",text = "Tên sản phẩm",anchor="center")
        self.bang_gio_hang.heading("so_luong",text = "Số lượng",anchor="center")
        self.bang_gio_hang.heading("thanh_tien",text = "Thành tiền",anchor="center")
        self.bang_gio_hang.column("ma_sp",width=80,anchor="center")
        self.bang_gio_hang.column("ten_sp",width = 200,anchor="center")
        self.bang_gio_hang.column("so_luong",width=50,anchor="center")
        self.bang_gio_hang.column("thanh_tien",width =100,anchor="center")
        self.bang_gio_hang.grid(row=1,column=0,columnspan=5, sticky="nsew", padx=5, pady=5)

        # nút lưu đơn hàng 
        nut_luu_don_hang = ttk.Button(khung_gio_hang,text="Lưu đơn hàng",width=20,command = self.luu_don_hang,style="Accent.TButton")
        nut_luu_don_hang.grid(row=2,column=4, sticky="e", padx=5, pady=10)

        nut_cap_nhat_don_hang = ttk.Button(khung_gio_hang,text="Cập nhật đơn hàng",width=20,command=self.cap_nhat_don_hang)
        nut_cap_nhat_don_hang.grid(row=2,column=5,sticky="e",padx=5,pady=10)

        self.nut_xoa_don_hang = ttk.Button(khung_gio_hang,text="Xóa đơn hàng",width=20,command=self.xoa_don_hang,style="Danger.TButton")
        self.nut_xoa_don_hang.grid(row=2,column=6,sticky="e",padx=5,pady=10)

        nut_lam_moi_don_hang = ttk.Button(khung_gio_hang,text="Làm mới",width=12,command=self.lam_moi_form_dh)
        nut_lam_moi_don_hang.grid(row=2,column=3,sticky="e",padx=5,pady=10)

        # nạp dữ liệu vào Combobox
        self.nap_du_lieu_combobox()
        # tự sinh mã đơn hàng cho lần nhập đầu tiên
        self.lam_moi_form_dh()

    def tao_bang_khach_hang(self):
        # 1. Hiển thị danh sách khách hàng 
        cot = ("ma_kh","ten_kh","so_dien_thoai","dia_chi")
        self.bang_khach_hang = ttk.Treeview(self.tab_khach_hang,columns=cot,show="headings",height=8)
        self.bang_khach_hang.heading("ma_kh",text = "Mã khách hàng",anchor="center")
        self.bang_khach_hang.heading("ten_kh",text="Tên khách hàng",anchor="center")
        self.bang_khach_hang.heading("so_dien_thoai",text = "Số điện thoại",anchor="center")
        self.bang_khach_hang.heading("dia_chi",text ="Địa chỉ",anchor="center")
        self.bang_khach_hang.column("ma_kh",width=100,anchor="center")
        self.bang_khach_hang.column("ten_kh",width=200,anchor="center")
        self.bang_khach_hang.column("so_dien_thoai",width=120,anchor="center")
        self.bang_khach_hang.column("dia_chi",width=250,anchor="center")
        self.bang_khach_hang.pack(fill="both",expand=True,padx=5,pady=5)

        # Tạo khi click vào bảng thì tự động đưa lên form 
        self.bang_khach_hang.bind("<<TreeviewSelect>>",self.chon_khach_hang)

               # 2. Form nhập liệu 
        khung_form = ttk.Labelframe(self.tab_khach_hang, text="Thông tin khách hàng")
        khung_form.pack(fill="x", padx=5, pady=5)

        # Tạo Frame con ép sát lề trái
        khung_con = ttk.Frame(khung_form)
        khung_con.pack(anchor="w", padx=10, pady=10)

        # Hàng 1: Mã KH và Tên KH (Chú ý cha là khung_con)
        ttk.Label(khung_con, text="Mã khách hàng :").grid(row=0, column=0, padx=5, pady=10, sticky="e")
        self.entry_ma_khach_hang = ttk.Entry(khung_con, width=15)
        self.entry_ma_khach_hang.grid(row=0, column=1, padx=5, pady=10, sticky="w")

        ttk.Label(khung_con, text="Tên khách hàng :").grid(row=0, column=2, padx=20, pady=10, sticky="e")
        self.entry_ten_khach_hang = ttk.Entry(khung_con, width=25)
        self.entry_ten_khach_hang.grid(row=0, column=3, padx=5, pady=10, sticky="w")

        # Hàng 2: SĐT và Địa chỉ
        ttk.Label(khung_con, text="Số điện thoại : ").grid(row=1, column=0, padx=5, pady=10, sticky="e")
        self.entry_so_dien_thoai = ttk.Entry(khung_con, width=15)
        self.entry_so_dien_thoai.grid(row=1, column=1, padx=5, pady=10, sticky="w")

        ttk.Label(khung_con, text="Số nhà / Đường : ").grid(row=1, column=2, padx=20, pady=10, sticky="e")
        self.entry_dia_chi = ttk.Entry(khung_con, width=25)
        self.entry_dia_chi.grid(row=1, column=3, padx=5, pady=10, sticky="w")

        ttk.Label(khung_con,text="Tỉnh thành : ").grid(row=2,column=0,padx=5, pady=10, sticky="e")
        self.cb_tinh_thanh = ttk.Combobox(khung_con,width=25,state="readonly")
        self.cb_tinh_thanh['values'] = lay_danh_sach_tinh_thanh()
        self.cb_tinh_thanh.grid(row=2, column=1, columnspan=2, padx=5, pady=10, sticky="w")
         
        # 3. Các nút chức năng
        khung_nut = ttk.Frame(khung_con)
        khung_nut.grid(row=3, column=0, columnspan=4, pady=15, sticky="w")

        self.nut_them_khach_hang = ttk.Button(khung_nut, text="Thêm", command=self.them_khach_hang,style="Accent.TButton")
        self.nut_them_khach_hang.pack(side="left", padx=(0, 10))
        self.nut_xoa_khach_hang = ttk.Button(khung_nut, text="Xóa", command=self.xoa_khach_hang,style="Danger.TButton")
        self.nut_xoa_khach_hang.pack(side="left", padx=(0, 10))
        ttk.Button(khung_nut, text="Cập nhật", command=self.cap_nhat_khach_hang).pack(side="left", padx=(0, 10))
        ttk.Button(khung_nut, text="Làm mới", command=self.lam_moi_form_kh).pack(side="left")
        self.lam_moi_form_kh()   # sinh sẵn mã khách hàng

        self.tai_du_lieu_len_bang_khach_hang()

    def tai_du_lieu_len_bang_khach_hang(self):
        # Xóa các đơn hàng ban đầu , để tránh khi đọc thì sẽ ghi đè 
        for item in self.bang_khach_hang.get_children():
            self.bang_khach_hang.delete(item)

        danh_sach_kh  = self.bo_dieu_khien.he_thong.danh_sach_khach_hang
        for kh in danh_sach_kh :
            self.bang_khach_hang.insert("","end",values=(kh.ma_khach_hang,kh.ten_khach_hang,kh.so_dien_thoai,kh.dia_chi))

    def chon_khach_hang(self,event):
        item_chon = self.bang_khach_hang.selection()

        if not item_chon:
            #messagebox.showwarning("Cảnh báo",f"Không tìm thấy khách hàng ở dòng chọn {item_chon}")
            return

        # lấy dữ liệu của dòng item_chon 
        gia_tri = self.bang_khach_hang.item(item_chon[0],"values")
        # Đẩy lên form nhé 
        self.lam_moi_form_kh()
        dat_gia_tri_entry(self.entry_ma_khach_hang, gia_tri[0], chi_doc=True) # không cho sửa mã
        self.entry_ten_khach_hang.insert(0,gia_tri[1])
        self.entry_so_dien_thoai.insert(0,gia_tri[2])
        dia_chi_day_du = gia_tri[3]
        if "," in dia_chi_day_du:
            so_nha,tinh_thanh = dia_chi_day_du.rsplit(",",1)
            self.entry_dia_chi.insert(0,so_nha.strip())
            self.cb_tinh_thanh.set(tinh_thanh.strip())
        else:
            self.cb_tinh_thanh.set(dia_chi_day_du.strip())
        
    def lam_moi_form_kh(self):
        # mã khách hàng tự sinh, không cho nhập tay
        ma_moi = sinh_ma_tiep_theo([k.ma_khach_hang for k in self.bo_dieu_khien.he_thong.danh_sach_khach_hang],
                                   TIEN_TO_KHACH_HANG, 3)
        dat_gia_tri_entry(self.entry_ma_khach_hang, ma_moi, chi_doc=True)
        self.entry_ten_khach_hang.delete(0,tk.END)
        self.entry_so_dien_thoai.delete(0,tk.END)
        self.entry_dia_chi.delete(0,tk.END)
        self.cb_tinh_thanh.set('')
    
    def them_khach_hang(self):
        # luôn lấy mã mới nhất (kể cả khi đang chọn một dòng cũ trong bảng)
        ma_khach_hang = sinh_ma_tiep_theo([k.ma_khach_hang for k in self.bo_dieu_khien.he_thong.danh_sach_khach_hang],
                                          TIEN_TO_KHACH_HANG, 3)
        ten_khach_hang = self.entry_ten_khach_hang.get().strip()
        so_dien_thoai = self.entry_so_dien_thoai.get().strip()
        so_nha = self.entry_dia_chi.get().strip()
        tinh_thanh = self.cb_tinh_thanh.get().strip()

        if not ma_khach_hang or not ten_khach_hang or not so_dien_thoai or not so_nha or not tinh_thanh:
            messagebox.showwarning("Cảnh báo","Lỗi : vui lòng nhập đầy đủ mã, tên, số điện thoại, địa chỉ khách hàng")
            return 
        if not kiem_tra_so_dien_thoai(so_dien_thoai):
            messagebox.showerror("Lỗi","Số điện thoại không hợp lệ!\nPhải gồm 10 chữ số, bắt đầu bằng 03, 05, 07, 08, 09.")
            return
        dia_chi = f"{so_nha},{tinh_thanh}"
        try:
            khach_hang_moi = KhachHang(ma_khach_hang,ten_khach_hang,so_dien_thoai,dia_chi)
            ket_qua = self.bo_dieu_khien.he_thong.them_khach_hang(khach_hang_moi)
            messagebox.showinfo("Thành công",ket_qua)
            self.tai_du_lieu_len_bang_khach_hang()
            self.lam_moi_form_kh()
            self.nap_du_lieu_combobox()
        except ValueError as e:
            messagebox.showerror("Lỗi",f"{e}")

    def cap_nhat_khach_hang(self):
        ma_khach_hang = self.entry_ma_khach_hang.get().strip()
        ten_khach_hang = self.entry_ten_khach_hang.get().strip()
        so_dien_thoai = self.entry_so_dien_thoai.get().strip()
        so_nha = self.entry_dia_chi.get().strip()
        tinh_thanh = self.cb_tinh_thanh.get().strip()

        if not ma_khach_hang or not ten_khach_hang or not so_dien_thoai or not so_nha or not tinh_thanh:
            messagebox.showwarning("Cảnh báo","Lỗi : vui lòng nhập đầy đủ mã, tên, số điện thoại, địa chỉ khách hàng")
            return

        if not kiem_tra_so_dien_thoai(so_dien_thoai):
            messagebox.showerror("Lỗi","Số điện thoại không hợp lệ!\nPhải gồm 10 chữ số, bắt đầu bằng 03, 05, 07, 08, 09.")
            return
        try:
            """
            khach_hang = self.bo_dieu_khien.he_thong.tim_khach_hang_theo_ma(ma_khach_hang)
            if khach_hang:
                khach_hang.ten_khach_hang = ten_khach_hang
                khach_hang.so_dien_thoai = so_dien_thoai 
                khach_hang.dia_chi = so_dien_thoai
            """
            dia_chi = f"{so_nha},{tinh_thanh}"
            khach_hang_moi = KhachHang(ma_khach_hang,ten_khach_hang,so_dien_thoai,dia_chi)
            ket_qua = self.bo_dieu_khien.he_thong.update_khach_hang(khach_hang_moi)
            messagebox.showinfo("Thành công",ket_qua)
            self.tai_du_lieu_len_bang_khach_hang()
            self.lam_moi_form_kh()
            self.nap_du_lieu_combobox()
        except ValueError as e:
            messagebox.showerror("Lỗi",f"{e}")

    def xoa_khach_hang(self):
        item_chon = self.bang_khach_hang.selection()
        if not item_chon :
            messagebox.showwarning("Cảnh báo","Vui lòng chọn khách hàng muốn xóa")
            return 
        ma_khach_hang = self.bang_khach_hang.item(item_chon[0],"values")[0]

        if messagebox.askyesno("Xác nhận",f"Bạn có muốn xóa khách hàng {ma_khach_hang} (y/n)?"):
            try:
                ket_qua = self.bo_dieu_khien.he_thong.xoa_khach_hang(ma_khach_hang)
                messagebox.showinfo("Thành công",ket_qua)
                self.tai_du_lieu_len_bang_khach_hang()
                self.lam_moi_form_kh()
                self.nap_du_lieu_combobox()
            except ValueError as e:
                messagebox.showerror("Lỗi",str(e))

    def nap_du_lieu_combobox(self):
        # nạp danh sách khách hàng 
        ds_kh = [f"{kh.ma_khach_hang}-{kh.ten_khach_hang}" for kh in self.bo_dieu_khien.he_thong.danh_sach_khach_hang]
        self.cb_khach_hang['values'] = ds_kh 
        # nạp danh sách nhân viên 
        ds_nv = [f"{nv.ma_nhan_vien}-{nv.ten_nhan_vien}" for nv in self.bo_dieu_khien.he_thong.danh_sach_nhan_vien]
        self.cb_nhan_vien['values'] = ds_nv 
        # nạp danh sách sản phẩm
        ds_sp=[f"{sp.ma_san_pham}-{sp.ten_san_pham}" for sp in self.bo_dieu_khien.he_thong.danh_sach_san_pham]
        self.cb_san_pham['values'] = ds_sp 

    def xoa_dong_gio_hang(self):
        if self.don_hang_dang_chon:
            messagebox.showwarning("Cảnh báo","Đang xem đơn đã lưu. Bấm \"Làm mới\" để lập đơn mới.")
            return
        item_chon = self.bang_gio_hang.selection()
        if not item_chon:
            messagebox.showwarning("Cảnh báo","Vui lòng chọn dòng cần xóa trong giỏ hàng")
            return
        for item in item_chon:
            ma_sp = str(self.bang_gio_hang.item(item,"values")[0])
            self.gio_hang = [ct for ct in self.gio_hang if ct.san_pham.ma_san_pham != ma_sp]
            self.bang_gio_hang.delete(item)

    def them_gio_hang(self):
        if self.don_hang_dang_chon:
            messagebox.showwarning("Cảnh báo","Đang xem đơn đã lưu. Bấm \"Làm mới\" để lập đơn mới.")
            return
        chuoi_sp = self.cb_san_pham.get()
        if not chuoi_sp:
            messagebox.showwarning("Cảnh báo","Vui lòng chọn sản phẩm")
            return 

        ma_san_pham = chuoi_sp.split("-")[0].strip()

        # kiểm tra số lượng
        try:
            so_luong = int(self.entry_so_luong.get())
            if so_luong <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Lỗi","Số lượng phải là số nguyên lớn hơn 0")
            return 

        # tìm sản phẩm
        for sp in self.bo_dieu_khien.he_thong.danh_sach_san_pham:
            if sp.ma_san_pham.lower() == ma_san_pham.lower():
                # nếu sản phẩm đã có trong giỏ thì cộng dồn số lượng
                vi_tri = next((i for i, ct in enumerate(self.gio_hang)
                               if ct.san_pham.ma_san_pham == sp.ma_san_pham), None)
                if vi_tri is not None:
                    so_luong += self.gio_hang[vi_tri].so_luong
                    self.gio_hang[vi_tri] = ChiTietDonHang(sp,so_luong)
                    for item in self.bang_gio_hang.get_children():
                        if str(self.bang_gio_hang.item(item,"values")[0]) == sp.ma_san_pham:
                            self.bang_gio_hang.item(item,values=(sp.ma_san_pham,sp.ten_san_pham,so_luong,f"{sp.gia_ban*so_luong:,.0f}"))
                            break
                else:
                    self.gio_hang.append(ChiTietDonHang(sp,so_luong))
                    self.bang_gio_hang.insert("","end",values=(sp.ma_san_pham,sp.ten_san_pham,so_luong,f"{sp.gia_ban*so_luong:,.0f}"))
                # xóa ô số lượng để người dùng phía sau nhập tiếp
                self.entry_so_luong.delete(0,tk.END)
                break

    def luu_don_hang(self):
        if self.don_hang_dang_chon:
            messagebox.showwarning("Cảnh báo","Đang xem đơn đã lưu. Bấm \"Làm mới\" để lập đơn mới.")
            return
        # 1 lấy thông tin từ các form 
        # mã đơn hàng luôn được hệ thống tự sinh
        ma_dh = sinh_ma_tiep_theo([d.ma_don_hang for d in self.bo_dieu_khien.he_thong.danh_sach_don_hang],
                                  TIEN_TO_DON_HANG)
        khoang_cach_str = self.entry_khoang_cach.get()
        chuoi_kh = self.cb_khach_hang.get()
        chuoi_nv = self.cb_nhan_vien.get()

        # kiểm tra dữ liệu 
        if not ma_dh or not chuoi_kh or not chuoi_nv or not khoang_cach_str:
            messagebox.showwarning("Cảnh báo","Vui lòng nhập đầy đủ thông tin : mã đơn hàng , khách hàng, khoảng cách, nhân viên")
            return

        # kiểm tra giỏ hàng xem xem là có rỗng không 
        if not self.gio_hang:
            messagebox.showwarning("Cảnh báo","Giỏ hàng đang rỗng chưa có sản phẩm nào")
            return
        
        # kiểm tra khoảng cách
        try:
            khoang_cach = float(khoang_cach_str)
            if khoang_cach <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Lỗi","Khoảng cách phải là số lớn hơn 0")
            return

        # tách chuỗi ma_kh, ma_nv trong combobox để tìm khách hàng và nhân viên 
        ma_kh = chuoi_kh.split("-")[0].strip()
        ma_nv = chuoi_nv.split("-")[0].strip()
        # tìm kiếm và thêm vào đơn hàng, bảng
        nhan_vien = None
        da_nhan_don = False
        try:
            khach_hang = self.bo_dieu_khien.he_thong.tim_khach_hang_theo_ma(ma_kh)
            nhan_vien = self.bo_dieu_khien.he_thong.tim_nhan_vien_theo_ma(ma_nv)
            if nhan_vien.so_don_dang_giao >= nhan_vien.gioi_han_don_hang:
                raise ValueError(f"Nhân viên {nhan_vien.ten_nhan_vien} đang giao "
                                 f"{nhan_vien.so_don_dang_giao}/{nhan_vien.gioi_han_don_hang} đơn, không thể nhận thêm!")

            # tạo đơn hàng mới 
            don_hang_moi = DonHang(ma_dh,khach_hang,khoang_cach,self.gio_hang)
            don_hang_moi.phan_cong_nhan_vien(nhan_vien)
            da_nhan_don = True   # nhân viên đã bị tính thêm 1 đơn đang giao
            # Cập nhật trạng thái 
            # Đơn mới để ở "Chờ xác nhận"; các bước tiếp theo dùng nút "Cập nhật trạng thái"
            ket_qua = self.bo_dieu_khien.he_thong.them_don_hang(don_hang_moi)
            da_nhan_don = False   # đã lưu thành công, không cần hoàn lại
            messagebox.showinfo("Thành công",ket_qua)
            
            # load lại bảng dữ liệu
            self.tai_du_lieu_len_bang()
            self.tai_du_lieu_len_bang_nhan_vien()
             # Reset form
            self.lam_moi_form_dh()   # sinh luôn mã đơn mới cho lần nhập tiếp theo
            self.entry_khoang_cach.delete(0, tk.END)
            self.cb_khach_hang.set('')
            self.cb_nhan_vien.set('')
            self.gio_hang.clear()
            for item in self.bang_gio_hang.get_children():
                self.bang_gio_hang.delete(item)
        except ValueError as e:
            if da_nhan_don and nhan_vien is not None:
                nhan_vien.giai_phong_don()   # lưu thất bại -> trả lại lượt nhận đơn, tránh lệch số đơn
            messagebox.showerror("Lỗi",f"{e}")

    def tao_bang_san_pham(self):
        cot = ("ma_sp","ten_sp","gia_ban","trong_luong")
        self.bang_san_pham = ttk.Treeview(self.tab_san_pham,columns=cot,show="headings",height=8)
        self.bang_san_pham.heading("ma_sp",text = "Mã sản phẩm")
        self.bang_san_pham.heading("ten_sp",text="Tên sản phẩm")
        self.bang_san_pham.heading("gia_ban",text = "Giá bán")
        self.bang_san_pham.heading("trong_luong",text="Trọng lượng")
        self.bang_san_pham.column("ma_sp",width=80,anchor="center")
        self.bang_san_pham.column("ten_sp",width=200,anchor="center")
        self.bang_san_pham.column("gia_ban",width=100,anchor="center")
        self.bang_san_pham.column("trong_luong",width=100,anchor="center")
        self.bang_san_pham.pack(fill="both",expand=True,padx=5,pady=5)

        self.bang_san_pham.bind("<<TreeviewSelect>>",self.chon_san_pham)
        
        khung_form = ttk.Labelframe(self.tab_san_pham,text="Thông tin sản phẩm")
        khung_form.pack(fill="x",padx=5,pady=5)

        # Tạo một Frame con để nhốt các ô nhập liệu lại, ép dồn về bên trái
        khung_con = ttk.Frame(khung_form)
        khung_con.pack(anchor="w", padx=10, pady=10)

        # Hàng 1: Mã SP và Tên SP (Chú ý: cha của các widget giờ là khung_con)
        ttk.Label(khung_con,text="Mã sản phẩm").grid(row=0,column=0,padx=5,pady=10, sticky="e")
        self.entry_ma_san_pham = ttk.Entry(khung_con, width=20)
        self.entry_ma_san_pham.grid(row=0,column=1,padx=5,pady=10, sticky="w")

        ttk.Label(khung_con,text="Tên sản phẩm").grid(row=0,column=2,padx=20,pady=10, sticky="e")
        self.entry_ten_san_pham = ttk.Entry(khung_con, width=30)
        self.entry_ten_san_pham.grid(row=0,column=3,padx=5,pady=10, sticky="w")

        # Hàng 2: Trọng lượng và Giá bán
        ttk.Label(khung_con,text="Trọng lượng").grid(row=1,column=0,padx=5,pady=10, sticky="e")
        self.entry_trong_luong = ttk.Entry(khung_con, width=20)
        self.entry_trong_luong.grid(row=1,column=1,padx=5,pady=10, sticky="w")

        ttk.Label(khung_con,text="Giá bán").grid(row=1,column=2,padx=20,pady=10, sticky="e")
        self.entry_gia_ban = ttk.Entry(khung_con, width=30)
        self.entry_gia_ban.grid(row=1,column=3,padx=5,pady=10, sticky="w")

        # Hàng 3: Checkbox Đặc tính
        self.var_de_vo = tk.BooleanVar()
        self.var_gia_tri_cao = tk.BooleanVar()
        
        ttk.Label(khung_con,text="Đặc tính").grid(row=2,column=0,padx=5,pady=10, sticky="e")
        
        khung_checkbox = ttk.Frame(khung_con)
        khung_checkbox.grid(row=2, column=1, columnspan=3, sticky="w")
        ttk.Checkbutton(khung_checkbox,text="Dễ vỡ",variable=self.var_de_vo).pack(side="left", padx=(0, 20))
        ttk.Checkbutton(khung_checkbox,text="Giá trị cao",variable=self.var_gia_tri_cao).pack(side="left")

        # Hàng 4: Các nút bấm 
        self.khung_nut_sp = ttk.Frame(khung_con)
        self.khung_nut_sp.grid(row=3, column=0, columnspan=4, pady=15, sticky="w")

        ttk.Button(self.khung_nut_sp,text="Thêm",command=self.them_san_pham,style="Accent.TButton").pack(side="left",padx=(0, 10))
        ttk.Button(self.khung_nut_sp,text="Xóa",command=self.xoa_san_pham,style="Danger.TButton").pack(side="left",padx=(0, 10))
        ttk.Button(self.khung_nut_sp,text="Cập nhật",command=self.cap_nhat_san_pham).pack(side="left",padx=(0, 10))
        ttk.Button(self.khung_nut_sp,text="Làm mới",command=self.lam_moi_form_sp).pack(side="left")
        self.lam_moi_form_sp()   # sinh sẵn mã sản phẩm
        
        self.tai_du_lieu_len_bang_san_pham()
        #self.tai_du_lieu_len_bang_san_pham()

    def tai_du_lieu_len_bang_san_pham(self):
        for item in self.bang_san_pham.get_children():
            self.bang_san_pham.delete(item)

        danh_sach = self.bo_dieu_khien.he_thong.danh_sach_san_pham
        for sp in danh_sach:
            self.bang_san_pham.insert("","end",values=(sp.ma_san_pham,sp.ten_san_pham,dinh_dang_so(sp.gia_ban),dinh_dang_so(sp.trong_luong)))

    def them_san_pham(self):
        # luôn lấy mã mới nhất (kể cả khi đang chọn một dòng cũ trong bảng)
        ma_san_pham = sinh_ma_tiep_theo([p.ma_san_pham for p in self.bo_dieu_khien.he_thong.danh_sach_san_pham],
                                        TIEN_TO_SAN_PHAM)
        ten_san_pham = self.entry_ten_san_pham.get().strip()
        try:
            gia_ban = float(self.entry_gia_ban.get().strip())
            trong_luong = float(self.entry_trong_luong.get().strip())
        except ValueError as e:
            messagebox.showerror("Lỗi","Giá bán và trọng lượng phải số và lớn hơn 0")
            return

        if gia_ban <= 0 or trong_luong <= 0:
            messagebox.showerror("Lỗi","Giá bán và trọng lượng phải lớn hơn 0")
            return
        try:
            sp_moi = SanPham(ma_san_pham,ten_san_pham,gia_ban,trong_luong)
            if self.var_de_vo.get():
                sp_moi.them_dac_tinh(DacTinhDeVo())
            if self.var_gia_tri_cao.get():
                sp_moi.them_dac_tinh(DacTinhGiaTriCao())

            ket_qua = self.bo_dieu_khien.he_thong.them_san_pham(sp_moi)
            messagebox.showinfo("Thành công",ket_qua)
            self.tai_du_lieu_len_bang_san_pham()
            self.lam_moi_form_sp()
            self.nap_du_lieu_combobox()
        except ValueError as e:
            messagebox.showerror("Lỗi",str(e))

    def lam_moi_form_sp(self):
        # mã sản phẩm tự sinh, không cho nhập tay
        ma_moi = sinh_ma_tiep_theo([p.ma_san_pham for p in self.bo_dieu_khien.he_thong.danh_sach_san_pham],
                                   TIEN_TO_SAN_PHAM)
        dat_gia_tri_entry(self.entry_ma_san_pham, ma_moi, chi_doc=True)
        self.entry_ten_san_pham.delete(0,tk.END)
        self.entry_gia_ban.delete(0,tk.END)
        self.entry_trong_luong.delete(0,tk.END)
        self.var_de_vo.set(False)
        self.var_gia_tri_cao.set(False)

    def xoa_san_pham(self):
        item_chon = self.bang_san_pham.selection()
        if not item_chon:
            messagebox.showwarning("Cảnh báo","Vui lòng chọn sản phẩm muốn xóa")
            return 
        ma_san_pham = self.bang_san_pham.item(item_chon[0],"values")[0]
        if messagebox.askyesno("Xác nhận",f"Bạn có muốn xóa sản phẩm {ma_san_pham}(y/n)?"):
            try:
                ket_qua = self.bo_dieu_khien.he_thong.xoa_san_pham(ma_san_pham)
                messagebox.showinfo("Thành công",ket_qua)
                self.tai_du_lieu_len_bang_san_pham()
                self.lam_moi_form_sp()
                self.nap_du_lieu_combobox()
            except ValueError as e:
                messagebox.showerror("Lỗi",str(e))
                return

    def cap_nhat_san_pham(self):
        ma_san_pham = self.entry_ma_san_pham.get().strip()
        ten_san_pham = self.entry_ten_san_pham.get().strip()
        gia_ban_str = self.entry_gia_ban.get().strip()
        trong_luong_str = self.entry_trong_luong.get().strip()

        if not ma_san_pham or not ten_san_pham or not gia_ban_str or not trong_luong_str:
            messagebox.showwarning("Cảnh báo","Vui lòng nhập mã, tên, giá bán, trọng lượng")
            return
        try:
            gia_ban = float(gia_ban_str)
            trong_luong = float(trong_luong_str)
        except ValueError as e:
            messagebox.showerror("Lỗi","Trọng lượng và giá bán phải là số , và lớn hơn 0")
            return 

        if gia_ban <= 0 or trong_luong <= 0:
            messagebox.showerror("Lỗi","Giá bán và trọng lượng phải lớn hơn 0")
            return
        try:
            sp_moi = SanPham(ma_san_pham,ten_san_pham,gia_ban,trong_luong)
            if self.var_de_vo.get():
                sp_moi.them_dac_tinh(DacTinhDeVo())
            if self.var_gia_tri_cao.get():
                sp_moi.them_dac_tinh(DacTinhGiaTriCao())
            ket_qua = self.bo_dieu_khien.he_thong.update_san_pham(sp_moi)
            messagebox.showinfo("Thành công",ket_qua)
            self.tai_du_lieu_len_bang_san_pham()
            self.lam_moi_form_sp()
            self.nap_du_lieu_combobox()
        except ValueError as e:
            messagebox.showerror("Lỗi",str(e))
            return  

    def chon_san_pham(self,event):
        item_chon = self.bang_san_pham.selection()

        if not item_chon :
            return 
        
        gia_tri = self.bang_san_pham.item(item_chon[0],"values")
        self.lam_moi_form_sp()
        dat_gia_tri_entry(self.entry_ma_san_pham, gia_tri[0], chi_doc=True)
        self.entry_ten_san_pham.insert(0,gia_tri[1])
        # giá và trọng lượng lấy từ dữ liệu gốc (bảng đang hiển thị dạng 15,000)
        sp = next((x for x in self.bo_dieu_khien.he_thong.danh_sach_san_pham
                   if str(x.ma_san_pham) == str(gia_tri[0])), None)
        if sp:
            self.entry_gia_ban.insert(0,dinh_dang_so_tho(sp.gia_ban))
            self.entry_trong_luong.insert(0,dinh_dang_so_tho(sp.trong_luong))
        if sp:
            self.var_de_vo.set(any(isinstance(d, DacTinhDeVo) for d in sp.danh_sach_dac_tinh))
            self.var_gia_tri_cao.set(any(isinstance(d, DacTinhGiaTriCao) for d in sp.danh_sach_dac_tinh))

    def tai_du_lieu_len_bang(self):
        # xóa dữ liệu trên bảng cũ , tránh trường hợp trùng dữ liệu
        for item in self.ban_don_hang.get_children():
            self.ban_don_hang.delete(item)

        # lấy danh sách đơn hàng từ hệ thống quản lý đơn hàng (Backend)
        danh_sach = self.bo_dieu_khien.he_thong.danh_sach_don_hang
        for dh in danh_sach:
            ten_nv = dh.nhan_vien_giao_hang.ten_nhan_vien if dh.nhan_vien_giao_hang else "Chưa phân công"
            ngay_tao = dh.ngay_tao.strftime("%d/%m/%Y %H:%M")
            # chèn dữ liệu vào bảng đơn hàng 
            self.ban_don_hang.insert("","end",values=(dh.ma_don_hang,dh.khach_hang.ten_khach_hang,ten_nv,dh.trang_thai.value,ngay_tao))

    def dang_xuat(self):
        self.destroy()
        self.bo_dieu_khien.hien_thi_lai_dang_nhap()

    def tao_bang_nhan_vien(self):
        cot = ("ma_nv","ten_nv","so_don","gioi_han")
        self.bang_nhan_vien = ttk.Treeview(self.tab_nhan_vien,columns=cot,show="headings",height=8)
        self.bang_nhan_vien.heading("ma_nv",text="Mã nhân viên",anchor="center")
        self.bang_nhan_vien.heading("ten_nv",text="Tên nhân viên",anchor="center")
        self.bang_nhan_vien.heading("so_don",text="Số đơn đang giao",anchor="center")
        self.bang_nhan_vien.heading("gioi_han",text="Giới hạn đơn hàng",anchor="center")

        self.bang_nhan_vien.column("ma_nv",width=100,anchor="center")
        self.bang_nhan_vien.column("ten_nv",width=200,anchor="center")
        self.bang_nhan_vien.column("so_don",width=120,anchor="center")
        self.bang_nhan_vien.column("gioi_han",width=150,anchor="center")
        self.bang_nhan_vien.pack(fill="both",expand=True,padx=5,pady=5)
        # dòng tô đỏ = nhân viên đang giao vượt giới hạn
        self.bang_nhan_vien.tag_configure("qua_gioi_han",background="#fee2e2",foreground="#b91c1c")
        
        # gắn sự kiện click bảng nhân viên
        self.bang_nhan_vien.bind("<<TreeviewSelect>>",self.chon_nhan_vien)

        khung_form = ttk.LabelFrame(self.tab_nhan_vien,text="Thông tin nhân viên")
        khung_form.pack(fill="x",padx=5,pady=5)

        khung_con = ttk.Frame(khung_form)
        khung_con.pack(anchor="w",padx=10,pady=10)

        ttk.Label(khung_con,text="Mã nhân viên : ").grid(row=0,column=0,padx=5,pady=10,sticky="e")
        self.entry_ma_nhan_vien = ttk.Entry(khung_con,width=20)
        self.entry_ma_nhan_vien.grid(row=0,column=1,padx=5,pady=10,sticky="w")

        ttk.Label(khung_con,text="Tên nhân viên : ").grid(row=0,column=2,padx=5,pady=10,sticky="e")
        self.entry_ten_nhan_vien = ttk.Entry(khung_con,width=30)
        self.entry_ten_nhan_vien.grid(row=0,column=3,padx=5,pady=10,sticky="w")

        ttk.Label(khung_con,text="Số đơn đang giao : ").grid(row=1,column=0,padx=5,pady=10,sticky="e")
        self.entry_so_don_dang_giao = ttk.Entry(khung_con,width=20)
        self.entry_so_don_dang_giao.grid(row=1,column=1,padx=5,pady=10,sticky="w")

        ttk.Label(khung_con,text="Giới hạn đơn hàng : ").grid(row=1,column=2,padx=5,pady=10,sticky="e")
        self.entry_gioi_han_don_hang = ttk.Entry(khung_con,width=30)
        self.entry_gioi_han_don_hang.grid(row=1,column=3,padx=5,pady=10,sticky="w")

        self.khung_nut_nv = ttk.Frame(khung_con)
        self.khung_nut_nv.grid(row=2,column=0,columnspan=4,pady=15,sticky="w")

        ttk.Button(self.khung_nut_nv,text="Thêm",command=self.them_nhan_vien,style="Accent.TButton").pack(side="left",padx=(0,10))
        ttk.Button(self.khung_nut_nv,text="Xóa",command=self.xoa_nhan_vien,style="Danger.TButton").pack(side="left",padx=(0,10))
        ttk.Button(self.khung_nut_nv,text="Cập nhật",command=self.cap_nhat_nhan_vien).pack(side="left",padx=(0,10))
        ttk.Button(self.khung_nut_nv,text="Làm mới",command=self.lam_moi_form_nv).pack(side="left",padx=(0,10))
        ttk.Button(self.khung_nut_nv,text="Đồng bộ số đơn",command=self.dong_bo_so_don_nhan_vien).pack(side="left")
        self.lam_moi_form_nv()   # sinh sẵn mã nhân viên

        self.tai_du_lieu_len_bang_nhan_vien()

    def tai_du_lieu_len_bang_nhan_vien(self):
        for item in self.bang_nhan_vien.get_children():
            self.bang_nhan_vien.delete(item)

        danh_sach = self.bo_dieu_khien.he_thong.danh_sach_nhan_vien
        for nv in danh_sach:
            qua_gioi_han = nv.so_don_dang_giao > nv.gioi_han_don_hang
            self.bang_nhan_vien.insert("","end",
                                       values=(nv.ma_nhan_vien,nv.ten_nhan_vien,nv.so_don_dang_giao,nv.gioi_han_don_hang),
                                       tags=("qua_gioi_han",) if qua_gioi_han else ())

    def dong_bo_so_don_nhan_vien(self):
        """Sửa số đơn đang giao bị lệch (VD: NV09 ghi 4 đơn nhưng thực tế khác) theo các đơn hàng thật."""
        he_thong = self.bo_dieu_khien.he_thong
        khac = he_thong.dong_bo_so_don_dang_giao(ap_dung=False)
        if not khac:
            messagebox.showinfo("Thông báo","Số đơn đang giao của mọi nhân viên đã khớp với các đơn hàng.")
            return
        chi_tiet = "\n".join(f"{nv.ma_nhan_vien} - {nv.ten_nhan_vien}: đang ghi {cu}, thực tế {moi}"
                             for nv, cu, moi in khac)
        if messagebox.askyesno("Xác nhận",f"Các nhân viên sau đang bị lệch số đơn:\n{chi_tiet}\n\nCập nhật lại cho đúng?"):
            he_thong.dong_bo_so_don_dang_giao(ap_dung=True)
            self.tai_du_lieu_len_bang_nhan_vien()
            self.lam_moi_form_nv()
            messagebox.showinfo("Thành công","Đã đồng bộ số đơn đang giao.")

    def chon_nhan_vien(self,event):
        item_chon = self.bang_nhan_vien.selection()
        if not item_chon :
            return 
        gia_tri = self.bang_nhan_vien.item(item_chon[0],"values")
        self.lam_moi_form_nv()
        dat_gia_tri_entry(self.entry_ma_nhan_vien, gia_tri[0], chi_doc=True)
        self.entry_ten_nhan_vien.insert(0,gia_tri[1])
        dat_gia_tri_entry(self.entry_so_don_dang_giao, gia_tri[2], chi_doc=True)
        self.entry_gioi_han_don_hang.insert(0,gia_tri[3])

    def them_nhan_vien(self):
        # luôn lấy mã mới nhất (kể cả khi đang chọn một dòng cũ trong bảng)
        ma_nv = sinh_ma_tiep_theo([n.ma_nhan_vien for n in self.bo_dieu_khien.he_thong.danh_sach_nhan_vien],
                                  TIEN_TO_NHAN_VIEN)
        ten_nv = self.entry_ten_nhan_vien.get().strip()
        so_don_dang_giao_str = self.entry_so_don_dang_giao.get().strip()
        gioi_han_don_hang_str = self.entry_gioi_han_don_hang.get().strip()

        try:
            so_don_dang_giao = int(so_don_dang_giao_str)
            gioi_hang_don_hang = int(gioi_han_don_hang_str)
            if so_don_dang_giao < 0 or gioi_hang_don_hang <= 0:
                raise ValueError
        except ValueError :
            messagebox.showerror("Lỗi","Số đơn đang giao , và giới hạn đơn hàng phải là số và lớn hơn 0")
            return 
            
        if not ma_nv or not ten_nv :
            messagebox.showwarning("Cảnh báo","Vui lòng nhập mã , tên nhân viên")
            return

        if so_don_dang_giao > gioi_hang_don_hang:
            messagebox.showerror("Lỗi",f"Số đơn đang giao ({so_don_dang_giao}) không được vượt quá giới hạn đơn hàng ({gioi_hang_don_hang})!")
            return
        try:
            nv_moi = NhanVienGiaoHang(ma_nv,ten_nv,so_don_dang_giao,gioi_hang_don_hang)
            ket_qua = self.bo_dieu_khien.he_thong.them_nhan_vien(nv_moi)
            messagebox.showinfo("Thành công",ket_qua)
            self.tai_du_lieu_len_bang_nhan_vien()
            self.lam_moi_form_nv()
            self.nap_du_lieu_combobox()
        except ValueError as e:
            messagebox.showerror("Lỗi",str(e))

    def lam_moi_form_nv(self):
        # mã nhân viên tự sinh; nhân viên mới có 0 đơn đang giao (số đơn do hệ thống tính, không nhập tay)
        ma_moi = sinh_ma_tiep_theo([n.ma_nhan_vien for n in self.bo_dieu_khien.he_thong.danh_sach_nhan_vien],
                                   TIEN_TO_NHAN_VIEN)
        dat_gia_tri_entry(self.entry_ma_nhan_vien, ma_moi, chi_doc=True)
        self.entry_ten_nhan_vien.delete(0,tk.END)
        dat_gia_tri_entry(self.entry_so_don_dang_giao, "0", chi_doc=True)
        self.entry_gioi_han_don_hang.delete(0,tk.END)

    def xoa_nhan_vien(self):
        item_chon = self.bang_nhan_vien.selection()
        if not item_chon:
            messagebox.showwarning("Cảnh báo","Vui lòng chọn nhân viên muốn xóa")
            return 

        ma_nv = self.bang_nhan_vien.item(item_chon[0],"values")[0]
        if messagebox.askyesno("Xác nhận",f"Bạn có muốn xóa nhân viên {ma_nv}(y/n)?"):
            try:
                ket_qua = self.bo_dieu_khien.he_thong.xoa_nhan_vien(ma_nv)
                messagebox.showinfo("Thành công",ket_qua)
                self.tai_du_lieu_len_bang_nhan_vien()
                self.lam_moi_form_nv()
                self.nap_du_lieu_combobox()
            except ValueError as e:
                messagebox.showerror("Lỗi",str(e))

    def cap_nhat_nhan_vien(self):
        ma_nv = self.entry_ma_nhan_vien.get().strip()
        ten_nv = self.entry_ten_nhan_vien.get().strip()
        so_don_dang_giao_str = self.entry_so_don_dang_giao.get().strip()
        gioi_han_don_hang_str = self.entry_gioi_han_don_hang.get().strip()
        
        try:
            so_don_dang_giao = int(so_don_dang_giao_str)
            gioi_hang_don_hang = int(gioi_han_don_hang_str)
            if so_don_dang_giao < 0 or gioi_hang_don_hang <= 0:
                 raise ValueError
        except ValueError :
                messagebox.showerror("Lỗi","Số đơn đang giao , và giới hạn đơn hàng phải là số và lớn hơn 0")
                return
                    
        if not ma_nv or not ten_nv :
            messagebox.showwarning("Cảnh báo","Vui lòng nhập mã , tên nhân viên")
            return  
            
        
        if so_don_dang_giao > gioi_hang_don_hang:
            messagebox.showerror("Lỗi",f"Số đơn đang giao ({so_don_dang_giao}) không được vượt quá giới hạn đơn hàng ({gioi_hang_don_hang})!")
            return
        try:
            nv_moi = NhanVienGiaoHang(ma_nv,ten_nv,so_don_dang_giao,gioi_hang_don_hang)
            ket_qua = self.bo_dieu_khien.he_thong.update_nhan_vien(nv_moi)
            messagebox.showinfo("Thành công",ket_qua)
            self.tai_du_lieu_len_bang_nhan_vien()
            self.lam_moi_form_nv()
            self.nap_du_lieu_combobox()
        except ValueError as e:
            messagebox.showerror("Lỗi",str(e))

    def cap_nhat_don_hang(self):
        if not self.don_hang_dang_chon:
            messagebox.showwarning("Cảnh báo","Vui lòng chọn một đơn hàng trong bảng để cập nhật")
            return
        ma_dh = self.don_hang_dang_chon
        khoang_cach_moi_str = self.entry_khoang_cach.get().strip()
        chuoi_nv = self.cb_nhan_vien.get()


        if not ma_dh or not khoang_cach_moi_str :
            messagebox.showwarning("Cảnh báo","Vui lòng nhập đầy đủ mã đơn hàng, khoảng cách ")
            return 

        try:
            khoang_cach_moi = float(khoang_cach_moi_str)
            if khoang_cach_moi <= 0:
                raise ValueError
        except ValueError :
            messagebox.showerror("Lỗi","Khoảng cách mới phải lớn 0 và là số")
            return 

        try:
            dh = self.bo_dieu_khien.he_thong.tim_don_hang_theo_ma(ma_dh)
            ket_qua_list = []
            if khoang_cach_moi != dh.khoang_cach:
                ket_qua = self.bo_dieu_khien.he_thong.update_don_hang(ma_dh,khoang_cach_moi)
                ket_qua_list.append(ket_qua)

            if chuoi_nv:
                ma_nv_moi = chuoi_nv.split("-", 1)[0].strip()
                nv_moi = self.bo_dieu_khien.he_thong.tim_nhan_vien_theo_ma(ma_nv_moi)
                if nv_moi is not dh.nhan_vien_giao_hang:
                    if nv_moi.so_don_dang_giao >= nv_moi.gioi_han_don_hang:
                        raise ValueError(f"Nhân viên {nv_moi.ten_nhan_vien} đang giao "
                                         f"{nv_moi.so_don_dang_giao}/{nv_moi.gioi_han_don_hang} đơn, không thể nhận thêm!")
                    dh.phan_cong_nhan_vien(nv_moi)
                    self.bo_dieu_khien.he_thong.luu_du_lieu()
                    ket_qua_list.append(f"[->] Đã phân công nhân viên {nv_moi.ten_nhan_vien} cho đơn {ma_dh}")
            if not ket_qua_list :
                messagebox.showinfo("Thông báo", "Không có thông tin nào thay đổi!")
                return
            messagebox.showinfo("Thành công","\n".join(ket_qua_list))
            self.tai_du_lieu_len_bang()
            self.tai_du_lieu_len_bang_nhan_vien()
            self.lam_moi_form_dh()
        except ValueError as e:
            messagebox.showerror("Lỗi",str(e))
            return

    def chon_don_hang(self,event):
        item_chon = self.ban_don_hang.selection()

        if not item_chon:
            return 

        gia_tri = self.ban_don_hang.item(item_chon[0],"values")
        ma_dh = gia_tri[0]
        try :
            dh = self.bo_dieu_khien.he_thong.tim_don_hang_theo_ma(ma_dh)
            self.lam_moi_form_dh()
            #self.entry_ma_don.delete(0,tk.END)
            dat_gia_tri_entry(self.entry_ma_don, dh.ma_don_hang, chi_doc=True)
            self.don_hang_dang_chon = dh.ma_don_hang
            # chỉ hiện các trạng thái được phép chuyển tới từ trạng thái hiện tại
            self.cb_trang_thai['values'] = [t.value for t in CHUYEN_HOP_LE[dh.trang_thai]]
            self.cb_khach_hang.set(f"{dh.khach_hang.ma_khach_hang}-{dh.khach_hang.ten_khach_hang}")
            self.cb_khach_hang.config(state="readonly")
            #self.entry_khoang_cach.delete(0,tk.END)
            self.entry_khoang_cach.insert(0,dh.khoang_cach)
            if dh.nhan_vien_giao_hang:
                self.cb_nhan_vien.set(f"{dh.nhan_vien_giao_hang.ma_nhan_vien}-{dh.nhan_vien_giao_hang.ten_nhan_vien}")
            for ct in dh.danh_sach_san_pham:
                self.bang_gio_hang.insert(
                    "", "end",
                    values=(ct.san_pham.ma_san_pham, ct.san_pham.ten_san_pham, ct.so_luong, f"{ct.thanh_tien():,.0f}")
                )   
        except ValueError as e:
            messagebox.showerror("Lỗi",str(e))

    def cap_nhat_trang_thai_don_hang(self):
        ma_dh = self.don_hang_dang_chon
        if not ma_dh:
            messagebox.showwarning("Cảnh báo","Vui lòng chọn một đơn hàng trong bảng")
            return
        trang_thai_moi = self.cb_trang_thai.get()
        if not trang_thai_moi:
            messagebox.showwarning("Cảnh báo","Vui lòng chọn trạng thái mới (đơn đã kết thúc thì không đổi được nữa)")
            return
        try:
            he_thong = self.bo_dieu_khien.he_thong
            dh = he_thong.tim_don_hang_theo_ma(ma_dh)
            dh.cap_nhat_trang_thai(TrangThai(trang_thai_moi))   # tự trả lượt giao cho nhân viên khi đơn kết thúc
            he_thong.luu_du_lieu()
            messagebox.showinfo("Thành công",f"Đơn {ma_dh} đã chuyển sang '{trang_thai_moi}'")
            self.tai_du_lieu_len_bang()
            self.tai_du_lieu_len_bang_nhan_vien()
            self.lam_moi_form_dh()
        except ValueError as e:
            messagebox.showerror("Lỗi",str(e))

    def xoa_don_hang(self):
        ma_don_hang = self.don_hang_dang_chon or ""

        if not ma_don_hang:
            messagebox.showwarning("Cảnh báo","Vui lòng chọn đơn hàng cần xóa trong bảng")
            return 

        try:
            if messagebox.askyesno("Xác nhận",f"Bạn có thật sự muốn xóa đơn hàng {ma_don_hang}(y/n)?"):
                self.bo_dieu_khien.he_thong.xoa_don_hang(ma_don_hang)
                messagebox.showinfo("Thành công",f"Đã xóa thành công đơn hàng mã {ma_don_hang}")
                self.tai_du_lieu_len_bang()
                self.lam_moi_form_dh()
        except ValueError as e:
            messagebox.showerror("Lỗi",str(e))

    def ap_dung_phan_quyen(self):
        if self.tai_khoan.quyen_truy_cap == QuyenTruyCap.NHAN_VIEN:
            # Nhân viên chỉ được XEM: ẩn toàn bộ form nhập + nút thêm/sửa/xóa ở cả 4 tab.
            # Mỗi tab gồm 1 bảng (Treeview) + 1 khung form (Labelframe) -> chỉ ẩn khung form.
            for ma_tab in self.notebook.tabs():
                tab = self.nametowidget(ma_tab)
                for con in tab.winfo_children():
                    if con.winfo_class() in ("TLabelframe", "Labelframe"):
                        con.pack_forget()

    def lam_moi_form_dh(self):
        # mã đơn hàng tự sinh, không cho nhập tay
        ma_moi = sinh_ma_tiep_theo([d.ma_don_hang for d in self.bo_dieu_khien.he_thong.danh_sach_don_hang],
                                   TIEN_TO_DON_HANG)
        dat_gia_tri_entry(self.entry_ma_don, ma_moi, chi_doc=True)
        self.cb_khach_hang.set('')
        self.cb_nhan_vien.set('')
        self.entry_khoang_cach.delete(0,tk.END)
        for item in self.bang_gio_hang.get_children():
            self.bang_gio_hang.delete(item)
        self.gio_hang.clear()
        self.don_hang_dang_chon = None
        self.cb_trang_thai.set('')
        self.cb_trang_thai['values'] = []

    def tao_tab_thong_ke(self):
        self.canvas_thong_ke = tk.Canvas(self.tab_thong_ke,bg="white", highlightthickness=0)
        self.canvas_thong_ke.pack(fill="both",expand=True,padx=10,pady=10)

    def xu_ly_chuyen_tab_thong_ke(self,event):
        tab_hien_tai = self.notebook.select()
        if tab_hien_tai == str(self.tab_thong_ke):
            self.ve_bieu_do_doanh_thu()

    def ve_bieu_do_doanh_thu(self):

        self.canvas_thong_ke.delete("all") # -> dùng cho xóa bản cũ để vẽ lại 

        # Đo kích thước thực tế của Canvas (để tự động căn chỉnh)
        rong = self.canvas_thong_ke.winfo_width()
        cao = self.canvas_thong_ke.winfo_height()
        if rong < 100: # Nếu Canvas chưa kịp load kích thước
            rong, cao = 1000, 700 

        # lấy dữ liệu từ backend lên bảng để vẽ doanh thu 
        doanh_thu = self.bo_dieu_khien.he_thong.thong_ke_doanh_thu()
        if not doanh_thu :
            self.canvas_thong_ke.create_text(400,300,text="Chưa có dữ liệu doanh thu",font = ("Segoe UI",14,"italic"),fill="gray")
            return 

        # thông số để vẽ bảng 
        # dùng để thiết lập khoảng cách rộng theo màn hình 
        le_trai = 100
        le_duoi = cao - 80
        le_tren = 80
        chieu_cao_toi_da = le_duoi - le_tren
        so_luong_sp = len(doanh_thu)
        do_rong_kha_dung = rong - (le_trai * 2)

        # Tự động tính độ rộng cột dựa trên số lượng sản phẩm
        khoang_cach = 30
        do_rong_cot = (do_rong_kha_dung - (khoang_cach * (so_luong_sp - 1))) / so_luong_sp
        x_hien_tai = le_trai 

        # Chặn độ rộng cột tối đa để không bị quá to nếu có ít sản phẩm
        do_rong_cot = min(do_rong_cot, 80)
        x_hien_tai = le_trai
       
        doanh_thu_max = max(doanh_thu.values())

        # vẽ từng cột 
        for ma_sp, tien in doanh_thu.items() :
            # chiều cao của mỗi cột dựa trên tiền 
            chieu_cao_cot = (tien/doanh_thu_max)*chieu_cao_toi_da
            # tính tọa độ của từng đỉnh 
            x1 = x_hien_tai 
            y1 = le_duoi - chieu_cao_cot # đỉnh của cột doanh thu  
            x2 = x1+do_rong_cot
            y2 = le_duoi

            self.canvas_thong_ke.create_rectangle(x1,y1,x2,y2,fill=MAU_CHINH,outline = MAU_CHINH_DAM)
            self.canvas_thong_ke.create_text(x1+(do_rong_cot/2),le_duoi+20,text=f"{ma_sp}",font = ("Segoe UI",9,"bold"))
            self.canvas_thong_ke.create_text(x1+(do_rong_cot/2),y1-15,text=f"{dinh_dang_so(tien)}",font=("Segoe UI",9),fill=MAU_CHU)
            x_hien_tai = x1 + khoang_cach

            self.canvas_thong_ke.create_line(le_trai - 10, le_duoi, x_hien_tai, le_duoi, width=2, fill="black") # Trục X
            self.canvas_thong_ke.create_line(le_trai, le_duoi, le_trai, 50, width=2, fill="black") # Trục Y

        # Ghi chú trục
        self.canvas_thong_ke.create_text(le_trai - 40, le_duoi, text="0", font=("Segoe UI", 10))
        self.canvas_thong_ke.create_text(rong - 50, le_duoi + 40, text="Sản phẩm", font=("Segoe UI", 12, "italic"), fill="gray")
        self.canvas_thong_ke.create_text(le_trai - 30, le_tren, text="VNĐ", font=("Segoe UI", 12, "italic"), fill="gray")

        self.canvas_thong_ke.create_text(400,30,"BIỂU ĐỒ DOANH THU THEO SẢN PHẨM", font=("Segoe UI", 16, "bold"), fill=MAU_CHINH)










                
    
            











        

class GiaoDienChinh:
    def __init__(self,cua_so_chinh):
        self.cua_so_chinh = cua_so_chinh
        self.cua_so_chinh.title("Hệ thống quản lý giao hàng nội bộ")
        ap_dung_giao_dien(self.cua_so_chinh)
        rong, cao = 1150, 780
        x = max((self.cua_so_chinh.winfo_screenwidth() - rong) // 2, 0)
        y = max((self.cua_so_chinh.winfo_screenheight() - cao) // 2 - 30, 0)
        self.cua_so_chinh.geometry(f"{rong}x{cao}+{x}+{y}")
        self.cua_so_chinh.minsize(1000, 680)

        # Khởi tạo kết nối với lại Backend 
        thu_muc_du_lieu = os.path.join(THU_MUC_DU_AN, "du_lieu_goc")
        if not os.path.isdir(thu_muc_du_lieu):
            messagebox.showerror("Lỗi khởi động", f"Không tìm thấy thư mục dữ liệu:\n{thu_muc_du_lieu}")
            self.cua_so_chinh.destroy()
            return
        try:
            self.he_thong = HeThongQuanLy(thu_muc_du_lieu)
        except Exception as e:
            messagebox.showerror("Lỗi khởi động",str(e))
            self.cua_so_chinh.destroy()
            return
        self.cua_so_chinh.title(f"Hệ thống quản lý giao hàng nội bộ - dữ liệu: {thu_muc_du_lieu}")

        # tạo khung chứa các màn hình 
        self.khung_chua = ttk.Frame(self.cua_so_chinh)
        self.khung_chua.pack(side="top", fill="both", expand=True)
        #khung_chua.grid_rowconfigure(0, weight=1)
        #khung_chua.grid_columnconfigure(0, weight=1)
        self.hien_thi_lai_dang_nhap()


    def chuyen_sang_man_hinh_chinh(self,tai_khoan):
        # xóa màn hình đăng nhập nếu có
        if hasattr(self,'khung_dang_nhap'):
            self.khung_dang_nhap.destroy()

        # tạo màn hình chính 
        self.khung_chinh = KhungManHinhChinh(self.khung_chua, self, tai_khoan)
        self.khung_chinh.pack(fill="both", expand=True)

    def hien_thi_lai_dang_nhap(self):
        # xóa màn hình chính nếu có
        if hasattr(self,'khung_chinh'):
            self.khung_chinh.destroy()
        # Khởi tạo Khung Đăng Nhập
        self.khung_dang_nhap = KhungDangNhap(self.khung_chua, self)
        self.khung_dang_nhap.pack(fill="both",expand=True)
                
        # Hiển thị Khung Đăng Nhập lên đầu tiên
        #self.khung_dang_nhap.tkraise()

if __name__ == "__main__":
    root = tk.Tk()
    app = GiaoDienChinh(root)
    root.mainloop()
