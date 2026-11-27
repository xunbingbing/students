import json

DATA_FILE = "students.json"

def load_all():
    """从磁盘读出全部记录，返回 dict 列表。文件不存在就返回空列表。"""
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save_all(records):
    """把 dict 列表全部写回磁盘。"""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=4)