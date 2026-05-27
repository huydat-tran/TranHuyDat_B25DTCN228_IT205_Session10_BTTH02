# PHÂN TÍCH NGHIỆP VỤ

# Input:
# - Lựa chọn menu chính và menu phụ
# - Tên bài hát (string)
# - Vị trí chèn/xóa (int)

# Output:
# - Danh sách bài hát hiện tại
# - Thông báo thêm, chèn, xóa bài hát
# - Danh sách sau khi sắp xếp
# - 3 bài hát đầu tiên trong playlist
# - Thông báo lỗi khi dữ liệu không hợp lệ

# Giải pháp:
# - Sử dụng List để lưu danh sách bài hát.
# - Dùng append() để thêm bài hát vào cuối danh sách.
# - Dùng insert() để chèn bài hát vào vị trí mong muốn.
# - Dùng remove() để xóa bài hát theo tên.
# - Dùng pop() để xóa bài hát theo vị trí.
# - Dùng sort() để sắp xếp danh sách theo bảng chữ cái.
# - Dùng slicing [:3] để lấy 3 bài hát đầu tiên.
# - Dùng len() để kiểm tra số lượng phần tử.
# - Dùng vòng lặp while để hiển thị menu liên tục.
# - Kiểm tra dữ liệu đầu vào bằng isdigit().

# PSEUDOCODE

# Khởi tạo playlist rỗng

# Lặp vô hạn:

#     Hiển thị menu chính
#     Nhập lựa chọn

#     Nếu chọn 1:
#         Hiển thị menu thêm bài hát
#         Nhập tên bài hát

#         Nếu thêm cuối:
#             append()

#         Nếu chèn vị trí:
#             Nhập index
#             Kiểm tra index hợp lệ
#             insert()

#     Nếu chọn 2:
#         Nếu playlist rỗng:
#             Thông báo lỗi
#         Ngược lại:
#             Hiển thị toàn bộ bài hát

#     Nếu chọn 3:
#         Nếu playlist rỗng:
#             Thông báo lỗi

#         Hiển thị menu xóa

#         Nếu xóa theo tên:
#             Tìm bài hát
#             remove()

#         Nếu xóa theo vị trí:
#             Nhập index
#             Kiểm tra index hợp lệ
#             pop()
#     Nếu chọn 4:
#         Nếu playlist rỗng:
#             Thông báo lỗi

#         Hiển thị menu sắp xếp/trích xuất

#         Nếu sắp xếp:
#             sort()

#         Nếu trích xuất:
#             Hiển thị 3 bài hát đầu tiên

#     Nếu chọn 5:
#         Thoát chương trình

#     Ngược lại:
#         Thông báo lựa chọn không hợp lệ

playlist = []

while True:
    print("\n===== MUSIC PLAYLIST MANAGEMENT =====")
    print("1. Thêm bài hát")
    print("2. Xem danh sách phát")
    print("3. Xóa bài hát")
    print("4. Sắp xếp và trích xuất danh sách")
    print("5. Thoát")
    choice = input('Nhập lựa chọn của bạn: ')

    match choice:
        case '1':
            print('\n---- THÊM BÀI HÁT ----')
            print('1. Thêm vào cuối danh sách')
            print('2. Chèn vào vị trí cụ thể')
            sub_choice = input('Nhập lựa chọn của bạn: ')

            song_name = input('Nhập tên bài hát mới: ').strip().title()

            if sub_choice == '1':
                playlist.append(song_name)

                print('Thêm bài hát thành công')
                print('Tổng số bài hát: ',len(playlist))

            elif sub_choice == '2':
                pos = int(input('Nhập vị trí muốn chèn vào'))

                if pos < 0 or pos > len(playlist):
                    print('Vị trí không hợp lệ')
                    continue
                else:
                    playlist.insert(pos, song_name)
                    print('CHèn bài hát thành công')
                    print('Tổng số bài hát: ',len(playlist))
            else:
                print('Lựa chọn không hợp lệ')

        case '2':
            if not playlist:
                print('Danh sách hiện đang trống')
                continue

            print('\n ==== DANH SÁCH PHÁT ====')

            for index, song in enumerate(playlist,start=1):
                print(f'{index}. {song}')
            
        case '3':
            if not playlist:
                print('Danh sách phát hiện đang trống')
                continue

            print('\n=== XÓA BÀI HÁT ===')
            print('1. Xóa theo tên')
            print('2. Xóa theo vị trí')

            sub_choice = input('Lựa chọn của bạn: ')

            if sub_choice == '1':
                song_name = input('Nhập tên bài hát muốn xóa: ').strip().title()

                for song in playlist:
                    if song == song_name:
                        playlist.remove(song)
                        print(f'Đã xóa bài hát {song_name} khỏi danh sách')
                        break
                else:
                    print('Không tìm thấy bài hát cần xóa')

            elif sub_choice == '2':
                index = int(input('Nhập vào vị trí cần xóa: '))

                if index <= 0 or index > len(playlist):
                        print("Vị trí không hợp lệ.")
                        continue
                
                removed_song = playlist.pop(index - 1)

                print(f'Đã xóa bài hát {removed_song}')
            else:
                print('Lựa chọn không hợp lệ')
        
        case '4':
            if not playlist:
                print("Danh sách phát hiện đang trống!")
                continue

            print('\n === SẮP XẾP VÀ TRÍCH XUẤT DANH SÁCH PHÁT ===')
            print('1. Sắp xếp danh sách phát theo bảng chữ cái A - Z')
            print('2. Hiển thị 3 bài hát đầu tiên')

            sub_choice = input('Lựa chọn của bạn: ')

            if sub_choice == '1':
                playlist.sort()

                print('Danh sách sau khi đã sắp xếp: ')

                for index, song in enumerate(playlist, start=1):
                    print(f'{index}. {song}')
            
            elif sub_choice == '2':
                print('3 bài hát đầu tiên: ')

                for song in playlist[:3]:
                       print(song)

            else:
                print('Lựa chọn không hợp lệ')
        
        case '5':
            print('Đang thoát chương trình')
            break
        
        case _:
            print('Lựa chọn sai')

