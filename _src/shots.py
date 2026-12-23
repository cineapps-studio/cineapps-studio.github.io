"""Real screenshots, told step by step. (file, height at 640 px wide, (caption vi, en), (alt vi, en)); every caption describes what is on that screen."""
H = 1447
HUE = [
    ("hue-1-edit", H, ("Đưa clip S-Log3 vào timeline. Hình còn xám và nhạt, đúng chất Log.", "Bring the S-Log3 clip into the timeline. It is flat and grey, as Log should be.")),
    ("hue-2-lut", H, ("Trang Color: node cuối cùng mang LUT S-Log3 → 709.", "The Color page: the last node carries the S-Log3 → 709 LUT.")),
    ("hue-3-luts", 601, ("LUT có sẵn cho S-Log3, LogC3, LogC4, V-Log và F-Log2; nhập thêm .cube của bạn.", "Built-in LUTs for S-Log3, LogC3, LogC4, V-Log and F-Log2; import your own .cube.")),
    ("hue-4-bypass", H, ("Bypass: tắt toàn bộ màu để nhìn lại clip gốc.", "Bypass: switch the whole grade off to see the original again.")),
    ("hue-5-lutonly", H, ("Tắt ba node đầu: chỉ còn LUT, màu đúng nhưng chưa có chất riêng.", "The first three nodes off: only the LUT is left. Correct, but without a look yet.")),
    ("hue-6-graded", H, ("Bật lại cả bốn node: nắng ấm hơn, mây rõ hơn, nhà vàng nổi lên.", "All four nodes on: warmer sun, clearer clouds, and the yellow building stands out.")),
    ("hue-7-render", H, ("Chọn khung, độ phân giải, số bit và codec rồi bấm Render.", "Pick the frame, resolution, bit depth and codec, then press Render.")),
    ("hue-8-saved", H, ("Xuất xong trong 10 giây, có ảnh trước / sau để chia sẻ.", "Exported in 10 seconds, with a before / after ready to share.")),
]
GARDEN = [
    ("pic-1-camera", H, ("Chụp RAW+JPEG, chỉnh tay ISO và màn trập, có histogram.", "Shoot RAW+JPEG with manual ISO and shutter, and a histogram.")),
    ("pic-2-captures", H, ("Ảnh vừa chụp nằm trong Captures, ghi rõ dung lượng RAW và JPEG.", "New photos land in Captures, with their RAW and JPEG sizes.")),
    ("pic-3-raw", H, ("Chọn mở file RAW (DNG) hay JPEG.", "Choose whether to open the RAW (DNG) or the JPEG.")),
    ("pic-4-light", H, ("Light: tăng phơi sáng, hạ vùng sáng và vùng tối.", "Light: exposure up, highlights and shadows down.")),
    ("pic-5-color", H, ("Color: nhiệt độ +13, bão hoà +19.", "Color: temperature +13, saturation +19.")),
    ("pic-6-mix", H, ("Mix: chỉ đẩy màu hồng của hoa giấy, các màu khác giữ nguyên.", "Mix: only the pink of the bougainvillea goes up; other colours stay.")),
    ("pic-7-effects", H, ("Effects: giảm nhẹ clarity và dehaze cho nắng mềm lại.", "Effects: a little less clarity and dehaze for softer sunlight.")),
    ("pic-8-masks", H, ("Bảy cách chọn vùng, từ cọ vẽ tới AI tách chủ thể.", "Seven ways to select an area, from a brush to AI subject selection.")),
    ("pic-9-radial", H, ("Gradient tròn đặt giữa bụi hoa, vùng chọn tô đỏ.", "A radial gradient over the flowers, with the selection in red.")),
    ("pic-10-feather", H, ("Feather 68: biên vùng chọn mềm hơn.", "Feather at 68 for a softer edge.")),
    ("pic-11-off", H, ("Ẩn vùng tô đỏ để xem đúng màu ảnh.", "Hide the red overlay to judge the real colours.")),
    ("pic-12-final", H, ("Quay lại Light, thêm tương phản cho ảnh có chiều sâu.", "Back to Light for more contrast and depth.")),
    ("pic-13-export", H, ("Xuất JPEG, PNG, WebP hoặc TIFF 16-bit; giữ EXIF.", "Export JPEG, PNG, WebP or 16-bit TIFF, with EXIF kept.")),
]
STREET = [
    ("pic-st-dials", 437, ("Máy ảnh trong app: chỉnh tay ISO, màn trập, nét và cân bằng trắng.", "The built-in camera: manual ISO, shutter, focus and white balance.")),
    ("pic-st-color", H, ("Mở RAW, chỉnh nhiệt độ và tint cho sạch ám màu.", "Open the RAW and clean up the cast with temperature and tint.")),
    ("pic-st-mask", H, ("Gradient tròn quanh hàng xe, vùng chọn tô đỏ.", "A radial gradient around the row of bikes, selection in red.")),
    ("pic-st-masked", H, ("Màu trong vùng chọn được chỉnh riêng.", "Colour adjusted only inside the selection.")),
    ("pic-st-effects", H, ("Dehaze +48 và vignette −36 để dồn mắt vào giữa ảnh.", "Dehaze +48 and vignette −36 pull the eye to the centre.")),
]
