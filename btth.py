from datetime import datetime
current_year = datetime.now().year

raw_input = "   nGuyen vaN aN  ;  2004   "
name = ''

while True : 
  print("""\n===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====
1. Hiển thị chuỗi dữ liệu gốc
2. Chuẩn hóa Họ tên và tính Tuổi
3. Tạo Mã ID và Email tự động
4. Thoát chương trình
=====================================""")
  
  choice = int(input('\nNhập lựa chọn của bạn(1-4): '))
  match choice :
    case 1 :
      print(f'Chuỗi dữ liệu gốc {raw_input}')
    case 2 :
      parts = raw_input.split(';')
      name = parts[0].strip().title()
      year_old = parts[1].strip()
      last_two = year_old[-2:]
      year_old = int(year_old)
      year_old = current_year - year_old 
      print('\n====== KẾT QUẢ CHUẨN HÓA DỮ LIỆU ====== ')
      print(f'Họ và tên : {name}')
      print(f'Tuổi hiện tại : {year_old}')
      print("=" * 39)
    case 3 :
      if name == '' :
        print("vui lòng chọn chức năng 2 để chẩn hóa dữ liệu trước !!")
        continue
      
      name_parts = name.split(" ")
      email = name_parts[0].lower()[0] + name_parts[1].lower()[0] + name_parts[2].lower() + "@company.com"
      
      member_id = name_parts[2].upper() + last_two
      print('==============================')
      print('===== THẺ THÀNH VIÊN MỚI =====')
      print('==============================')
      print(f'{"Họ và tên :":<10} {name}')
      print(f'{"Mã ID :":<10} {member_id}')
      print(f'{"Email :":<10} {email}')
      print('==============================')
      
    case 4 :
      print("Chương trình đã dừng")
      break
    case _ :
      print("Lựa chọn không hợp lệ")
      continue
    
    