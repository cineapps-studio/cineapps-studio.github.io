# CineApps website

https://cineapps-studio.github.io/ — trang web và chính sách quyền riêng tư của CineApps.

Nội dung nằm trong `_src/` (Jinja2). Sửa xong chạy `python3 _src/build.py` để tạo lại các trang.

`cinehue-pc/index.html` là trang riêng của CineHue PC, viết tay bằng tiếng Việt. Bản tiếng Anh `en/cinehue-pc/` do `build.py` tạo từ trang đó và bảng dịch `_src/pc_en.py`: sửa chữ trên trang tiếng Việt thì sửa cả bảng dịch rồi chạy lại `build.py` (thiếu chỗ nào nó báo chỗ đó). Khi mở bán, điền giá và link vào `SALE` ở cuối `cinehue-pc/index.html`.
