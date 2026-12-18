#W-8-1 run-sql

from pathlib import Path
import sqlite3
import csv

BASE = Path(__file__).parent
DATA = BASE/"data"/"poi.csv"



def csv_to_table(data,db_path,table_name):

#获得表头
    with open(data, newline ="", encoding='utf-8-sig') as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        headers = reader.fieldnames
        if not headers:
            raise ValueError("csv 文件为空或者没有表头")
        
        headers = [name.strip() for name in headers]
        

#类型自动判断功能
        def infer_type(values):
            values  = [value.strip() for value in values if value.strip()]
            if not values:
                return "TEXT"
            
            try:
                for value in values:
                    int(value)
                return "INTEGER"
            except ValueError:
                pass

            try:
                for value in values:
                    float(value)
                return "REAL"
            except ValueError:
                return "TEXT"
#遍历判断和收集
        column_types = []
        for name in headers:
            values = [row[name] for row in rows]
            column_types.append((name, infer_type(values)))
#写入数据库
        conn = sqlite3.connect(db_path)

        try:
            cursor = conn.cursor()

            column_defs = ",".join(f'"{name}"{data_type}'
                                    for name,data_type in column_types)

            placeholders = ",".join ("?" for _ in headers)
            column_names = ",".join(f'"{name}"'for name in headers)

            cursor.execute(f'CREATE TABLE IF NOT EXISTS "{table_name}"({column_defs})')

            insert_rows = [
            tuple(row.get(name, "") for name in headers)
            for row in rows
            ]

            cursor.executemany(
            f'INSERT INTO "{table_name}" ({column_names}) VALUES ({placeholders})',
            insert_rows
        )
            
            conn.commit()
        finally:
            conn.close()

            

csv_to_table(DATA, "database", "poi")    

conn = sqlite3.connect("database")
cursor = conn.cursor()
cursor.execute("SELECT * FROM poi")
for row in cursor.fetchall():
    print(row)

conn.close             
        

    
 

