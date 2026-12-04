# -*- coding: utf-8 -*-
"""
Olist 电商数据建库脚本
作用：把 9 个 CSV 变成 SQLite 数据库里的表，之后就能用 SQL 分析了

人话版说明：
  sqlite3.connect("olist.db")  = 创建一个叫 olist.db 的数据库文件（就像新建一个 Excel 工作簿）
  df.to_sql(...)               = 把 CSV 这张"表格"塞进数据库，变成一张"表"（就像 Excel 里的一个 sheet）
"""
import sqlite3
import pandas as pd

DATA_DIR = r"D:/file/5413数据库管理(周一1400)/olist"
DB_PATH = DATA_DIR + r"/olist.db"

# 要导入的表：CSV 文件名（去掉 .csv）-> 数据库里的表名
# 注意：geolocation 有 61MB 且做指标体系用不上，跳过
TABLES = {
    "olist_orders_dataset": "orders",          # 订单主表
    "olist_order_items_dataset": "order_items",  # 订单明细（每行一个商品）
    "olist_order_payments_dataset": "order_payments",  # 支付记录
    "olist_order_reviews_dataset": "order_reviews",    # 评价
    "olist_customers_dataset": "customers",    # 客户
    "olist_products_dataset": "products",      # 商品
    "olist_sellers_dataset": "sellers",        # 卖家
    "product_category_name_translation": "category_translation",  # 品类名英文翻译
}

# 1. 连接数据库（不存在会自动创建，这就是"建库"）
conn = sqlite3.connect(DB_PATH)
print("数据库已连接:", DB_PATH)

# 2. 逐张表导入
for csv_name, table_name in TABLES.items():
    df = pd.read_csv(DATA_DIR + "/" + csv_name + ".csv")
    df.to_sql(table_name, conn, if_exists="replace", index=False)
    print(f"  已导入 {table_name:20s} <- {csv_name}.csv  ({len(df)} 行)")

# 3. 验证：列出所有表和行数
print("\n=== 建库完成，最终表清单 ===")
tables_df = pd.read_sql_query(
    "SELECT name FROM sqlite_master WHERE type='table' ORDER BY name", conn
)
for name in tables_df["name"]:
    cnt = pd.read_sql_query(f'SELECT COUNT(*) AS c FROM "{name}"', conn)["c"][0]
    print(f"  {name:20s} {cnt} 行")

conn.close()
print("\n完成！现在可以用 SQL 查询 olist.db 了。")
