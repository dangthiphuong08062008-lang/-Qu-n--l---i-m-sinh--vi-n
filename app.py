#1. Tạo frame
import pandas as pd

data = {
    "Ho_ten": ["An", "Bình", "Chi", "Dũng", "Hà", "Lan", "Minh", "Nam", "Phúc", "Trang"],
    "Chuyen_can": [8.0, 8.5, 7.0, 9.0, 7.5, 6.0, 8.5, 7.0, 7.5, 9.5],
    "Giua_ky": [7.5, 8.0, 6.5, 9.0, 7.0, 5.5, 8.5, 6.5, 7.5, 9.0],
    "Cuoi_ky": [7.8, 8.3, 6.2, 9.2, 7.1, 6.0, 8.8, 7.0, 7.5, 9.4],
}

df = pd.DataFrame(data)
display(df)
#2. Tính điểm tổng kết
df["Tong_ket"] = (
    0.20 * df["Chuyen_can"] + 0.30 * df["Giua_ky"] + 0.50 * df["Cuoi_ky"]
).round(2)

def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)
display(df)
#3. Thống kê
diem_tb = df["Tong_ket"].mean()
max_diem = df["Tong_ket"].max()
min_diem = df["Tong_ket"].min()

sv_cao_nhat = df[df["Tong_ket"] == max_diem]["Ho_ten"].tolist()
sv_thap_nhat = df[df["Tong_ket"] == min_diem]["Ho_ten"].tolist()
so_sv_dat = (df["Tong_ket"] >= 5.0).sum()

print(f"Điểm tổng kết trung bình của lớp: {diem_tb:.2f}")
print(f"Điểm cao nhất: {max_diem:.2f} - {', '.join(sv_cao_nhat)}")
print(f"Điểm thấp nhất: {min_diem:.2f} - {', '.join(sv_thap_nhat)}")
print(f"Số sinh viên đạt (>= 5.0): {so_sv_dat}/{len(df)}")
#4. Trực quan hóa
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(9, 5))
ax.barh(df["Ho_ten"], df["Tong_ket"], color="#4A90E2")
ax.invert_yaxis()  # Hiển thị từ An -> Trang theo thứ tự từ trên xuống
ax.set_xlim(0, 10)
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Sinh viên")
ax.set_title("Biểu đồ điểm tổng kết của 10 sinh viên")
ax.grid(axis="x", linestyle="--", alpha=0.4)

plt.tight_layout()
plt.show()
%%writefile app.py
import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Quản lý điểm sinh viên", layout="centered")

# 1. Tạo DataFrame
data = {
    "Ho_ten": ["An", "Bình", "Chi", "Dũng", "Hà", "Lan", "Minh", "Nam", "Phúc", "Trang"],
    "Chuyen_can": [8.0, 8.5, 7.0, 9.0, 7.5, 6.0, 8.5, 7.0, 7.5, 9.5],
    "Giua_ky": [7.5, 8.0, 6.5, 9.0, 7.0, 5.5, 8.5, 6.5, 7.5, 9.0],
    "Cuoi_ky": [7.8, 8.3, 6.2, 9.2, 7.1, 6.0, 8.8, 7.0, 7.5, 9.4],
}
df = pd.DataFrame(data)

# 2. Tính điểm tổng kết
df["Tong_ket"] = (
    0.20 * df["Chuyen_can"] + 0.30 * df["Giua_ky"] + 0.50 * df["Cuoi_ky"]
).round(2)

# 3. Xếp loại
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# Tiêu đề chính
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# Bảng điểm
st.subheader("Bảng điểm lớp")
df_display = df.rename(columns={
    "Ho_ten": "Họ tên",
    "Chuyen_can": "Chuyên cần",
    "Giua_ky": "Giữa kỳ",
    "Cuoi_ky": "Cuối kỳ",
    "Tong_ket": "Tổng kết",
    "Xep_loai": "Xếp loại",
})
st.dataframe(df_display, use_container_width=True, hide_index=True)

# Thống kê
st.subheader("Thống kê tổng quan")
diem_tb = df["Tong_ket"].mean()
max_diem = df["Tong_ket"].max()
min_diem = df["Tong_ket"].min()

sv_max = ", ".join(df[df["Tong_ket"] == max_diem]["Ho_ten"].tolist())
sv_min = ", ".join(df[df["Tong_ket"] == min_diem]["Ho_ten"].tolist())
so_dat = int((df["Tong_ket"] >= 5.0).sum())

col1, col2, col3, col4 = st.columns(4)
col1.metric("Điểm TB lớp", f"{diem_tb:.2f}")
col2.metric("Cao nhất", f"{max_diem:.2f}", sv_max)
col3.metric("Thấp nhất", f"{min_diem:.2f}", sv_min)
col4.metric("Số SV đạt", f"{so_dat}/{len(df)}")

# Danh sách xổ xuống chọn sinh viên
st.subheader("Tra cứu chi tiết sinh viên")
selected_name = st.selectbox("Chọn sinh viên", df["Ho_ten"].tolist())
sv = df[df["Ho_ten"] == selected_name].iloc[0]

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Chuyên cần", f"{sv['Chuyen_can']:.2f}")
c2.metric("Giữa kỳ", f"{sv['Giua_ky']:.2f}")
c3.metric("Cuối kỳ", f"{sv['Cuoi_ky']:.2f}")
c4.metric("Tổng kết", f"{sv['Tong_ket']:.2f}")
c5.metric("Xếp loại", sv["Xep_loai"])

# Biểu đồ cột
st.subheader("Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(9, 4.8))
ax.barh(df["Ho_ten"], df["Tong_ket"], color="#4A90E2")
ax.invert_yaxis()
ax.set_xlim(0, 10)
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Sinh viên")
ax.set_title("Điểm tổng kết của 10 sinh viên")
ax.grid(axis="x", linestyle="--", alpha=0.4)
st.pyplot(fig)

# Footer chữ nhỏ
st.markdown("---")
st.caption("Người tạo ứng dụng: Họ tên của bạn — MSSV: MSSV của bạn")
# 1. Cài đặt Streamlit
!pip install -q streamlit

# 2. Lấy địa chỉ IP công khai (dùng để nhập mật khẩu khi truy cập localtunnel)
print("Sao chép địa chỉ IP dưới đây để điền vào Tunnel Password (nếu được yêu cầu):")
!curl ipv4.icanhazip.com

# 3. Khởi chạy Streamlit ngầm và mở cổng bằng localtunnel
!streamlit run app.py & npx localtunnel --port 8501
