# clean_manage.py
file_path = r"D:\db\\medical_api\\manage.py"

with open(file_path, "rb") as f:
    content = f.read()

cleaned = content.replace(b'\x00', b'')

with open(file_path, "wb") as f:
    f.write(cleaned)

print("manage.py очищено від нульових байтів.")