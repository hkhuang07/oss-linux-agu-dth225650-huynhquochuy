import PyPDF2
import os
import sys

def merge_pdfs(output_path, input_folder):
    # Khởi tạo đối tượng PdfMerger
    merger = PyPDF2.PdfMerger()
    
    # Lấy danh sách các file trong thư mục và sắp xếp theo tên
    files = [f for f in os.listdir(input_folder) if f.endswith('.pdf')]
    files.sort()
    
    print(f"Bắt đầu gộp {len(files)} file...")

    for filename in files:
        path = os.path.join(input_folder, filename)
        merger.append(path)
        print(f"Đã thêm: {filename}")

    # Xuất ra file PDF cuối cùng
    with open(output_path, "wb") as output_file:
        merger.write(output_file)
    
    merger.close()
    print(f"--- Thành công! File đã lưu tại: {output_path} ---")

if __name__ == "__main__":
    argc = len(sys.argv)
    if argc != 3:
        print("PDFMerge.py input_pdf_dir  output_file")
        exit()
    input_pdf_dir = sys.argv[1]
    output_file = sys.argv[2]
    merge_pdfs(output_file, input_pdf_dir)