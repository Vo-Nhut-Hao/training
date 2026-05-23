# import pandas as pd
# import numpy as np

# np.random.seed(42)

# df = pd.DataFrame({
#     'ngay': pd.date_range('2024-01-01', periods=100),
#     'san_pham': np.random.choice(['Ao', 'Quan', 'Giay'], 100),
#     'doanh_thu': np.random.randint(100, 1000, 100),
#     'so_luong': np.random.randint(1, 20, 100),
#     'khu_vuc': np.random.choice(['HCM', 'Ha Noi', 'Da Nang'], 100)
# })

# df.loc[5, 'doanh_thu'] = None
# df.loc[10, 'san_pham'] = None

# print(df.head(10))
# print("\nShape: ", df.shape)

# print("=== Du lieu thieu ===")
# print(df.isnull().sum())

# df['doanh_thu'] = df['doanh_thu'].fillna(df['doanh_thu'].mean())
# df = df.dropna(subset=['san_pham'])
# print("\nSau khi xu ly: ")
# print(df.isnull().sum())

# print("\n === Doanh thu theo san pham ===")
# theo_sanpham = df.groupby('san_pham')['doanh_thu'].sum().reset_index()
# print(theo_sanpham)

# print("\n === Doanh thu trung binh theo khu vuc ===")
# theo_khuvuc = df.groupby('khu_vuc')['doanh_thu'].mean().reset_index()
# print(theo_khuvuc)

# tong_khuvuc = df.groupby('khu_vuc')['doanh_thu'].sum()

# khuvuc_max = tong_khuvuc.idxmax()
# doanhthu_max = tong_khuvuc.max()

# print("Khu vuc co doanh thu lon nhat: ", khuvuc_max)
# print("Tong doanh thu: ", doanhthu_max)

# tong_theongay = df.groupby('ngay')['so_luong'].sum()
# ngay_max = tong_theongay.idxmax()
# soluong_max = tong_theongay.max()
# print("Ngay ban so luong nhieu nhat: ", ngay_max)
# print("Tong so luong: ", soluong_max)

# ao_HCM = df[(df['san_pham'] == 'Ao') & (df['khu_vuc'] == "HCM")]
# doanhthu_tb = ao_HCM['doanh_thu'].mean()
# print("doanh thu trung binh cua Ao tai HCM la: ", doanhthu_tb)

# df_sanpham = pd.DataFrame({
#     'san_pham': ['Ao', 'Quan', 'Giay'],
#     'gia_goc': [150, 200, 350],
#     'danh_muc': ['Trang phuc', 'Trang phuc', 'Phu kien']
# })

# print("=== Bang san pham ===")
# print(df_sanpham)

# df_merged = df.merge(df_sanpham, on='san_pham', how='left')
# print("\n=== Sau khi merged ===")
# print(df_merged.head(5))

# df_merged['loi_nhuan'] = df_merged['doanh_thu'] - (df_merged['gia_goc'] * df_merged['so_luong'])
# print("\n=== Loi nhuan theo san pham ===")
# print(df_merged.groupby('san_pham')['loi_nhuan'].sum())

#Bai tap
import pandas as pd

df = pd.read_csv('sales.csv')
print(df.head())

print(df.isnull().sum())

tong_doanh_thu = df.groupby('product_category')['total_price'].sum()
print("\n Tong doanh thu theo nganh: ")
print(tong_doanh_thu)

nganh_max = tong_doanh_thu.idxmax()
print("\n Nganh hang doanh thu cao nhat: ", nganh_max)
print("Doanh thu: ", tong_doanh_thu.max())

# doanh_thu_theo_ngay = df.groupby('Date')['Total'].sum()
# ngay_max = doanh_thu_theo_ngay.idxmax()
# print("\n Ngay doanh thu cao nhat: ", ngay_max)