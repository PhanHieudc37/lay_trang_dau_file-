import os
from pathlib import Path
from pypdf import PdfReader, PdfWriter

base_folder = r"d:\phan_hieu"

folders = [
    "1.GRV",
    "2. Bảng kê",
    "3. Hóa đơn",
    "4. Đơn thuốc",
    "5. Chẩn đoán hình ảnh",
    "6. Lab test",
    "7. Tóm tắt bệnh án"
]

for folder_name in folders:
    folder_path = os.path.join(base_folder, folder_name)
    
    if not os.path.exists(folder_path):
        print(f"Folder không tồn tại: {folder_path}")
        continue
    
    for file in os.listdir(folder_path):
        if file.lower().endswith(".pdf"):
            file_path = os.path.join(folder_path, file)
            
            try:
                reader = PdfReader(file_path)
                
                if len(reader.pages) > 0:
                    writer = PdfWriter()
                    writer.add_page(reader.pages[0])
                    
                    temp_file = file_path + ".temp"
                    with open(temp_file, "wb") as output_file:
                        writer.write(output_file)
                    
                    os.remove(file_path)
                    os.rename(temp_file, file_path)
                    
                    print(f"✓ Xử lý: {file}")
            except Exception as e:
                print(f"✗ Lỗi xử lý {file}: {str(e)}")

print("Hoàn tất!")
