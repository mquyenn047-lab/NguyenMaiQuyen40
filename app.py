import streamlit as st
#1. Tạo DataFrame
import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Ho_ten": ["Nguyễn Văn An", "Trần Thị Bình", "Lê Thị Chi", "Phạm Tiến Dũng", "Hoàng Thu Hà",
               "Vũ Ngọc Lan", "Đặng Quang Minh", "Bùi Hải Nam", "Đỗ Hoàng Phúc", "Ngô Thùy Trang"],
    "Chuyen_can": [8.0, 9.0, 7.0, 10.0, 8.0, 5.0, 9.0, 4.0, 8.0, 10.0],
    "Giua_ky":    [7.5, 8.0, 6.5, 9.0, 7.0, 6.0, 8.5, 4.5, 7.5, 9.5],
    "Cuoi_ky":    [8.0, 8.5, 6.0, 9.0, 7.5, 5.5, 9.0, 4.0, 7.5, 9.0],
}
df = pd.DataFrame(data)

#2. Tính điểm tổng kết (20% chuyên cần + 30% giữa kỳ + 50% cuối kỳ)
df["Tong_ket"] = (0.2 * df["Chuyen_can"] + 0.3 * df["Giua_ky"] + 0.5 * df["Cuoi_ky"]).round(2)

#3. Xếp loại sinh viên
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

#4. Thống kê
diem_tb = df["Tong_ket"].mean()
cao_nhat = df.loc[df["Tong_ket"].idxmax()]    # idxmax: vị trí dòng có điểm lớn nhất
thap_nhat = df.loc[df["Tong_ket"].idxmin()]   # idxmin: vị trí dòng có điểm nhỏ nhất
so_dat = (df["Tong_ket"] >= 5).sum()          # đếm số giá trị True

#6. Tiêu đề và bảng điểm
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
ten_cot = {"Ho_ten": "Họ tên", "Chuyen_can": "Chuyên cần", "Giua_ky": "Giữa kỳ",
           "Cuoi_ky": "Cuối kỳ", "Tong_ket": "Tổng kết", "Xep_loai": "Xếp loại"}
st.dataframe(df.rename(columns=ten_cot), hide_index=True)

#7. Hiển thị thống kê
st.header("Thống kê")
c1, c2 = st.columns(2)
c1.metric("Điểm trung bình của lớp", f"{diem_tb:.2f}")
c2.metric("Số sinh viên đạt", f"{so_dat}/{len(df)}")
st.success(f"Điểm cao nhất: {cao_nhat['Ho_ten']} ({cao_nhat['Tong_ket']})")
st.warning(f"Điểm thấp nhất: {thap_nhat['Ho_ten']} ({thap_nhat['Tong_ket']})")

#8. Chọn sinh viên để xem chi tiết
st.header("Tra cứu sinh viên")
chon = st.selectbox("Chọn sinh viên", df["Ho_ten"])
sv = df[df["Ho_ten"] == chon].iloc[0]
st.write(f"**Chuyên cần:** {sv['Chuyen_can']}")
st.write(f"**Giữa kỳ:** {sv['Giua_ky']}")
st.write(f"**Cuối kỳ:** {sv['Cuoi_ky']}")
st.write(f"**Điểm tổng kết:** {sv['Tong_ket']}")
st.write(f"**Xếp loại:** {sv['Xep_loai']}")

#9. Vẽ biểu đồ cột điểm tổng kết
fig, ax = plt.subplots(figsize=(10, 5))
ten = df["Ho_ten"].str.split().str[-1]   # lấy tên để trục gọn hơn
cot = ax.bar(ten, df["Tong_ket"], color="steelblue")
ax.bar_label(cot)
ax.set_title("Điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Sinh viên")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10)
st.header("Biểu đồ")
st.pyplot(fig)

#10. Thông tin người tạo (chữ nhỏ)
st.divider()
st.caption("Người tạo: HỌ VÀ TÊN CỦA BẠN - MSSV: MÃ SỐ CỦA BẠN")
