"""Masks, effect nodes and special tools of CineHue, for its own page and for cinehue-pc/ (build.py puts them there).
Each text is a (Vietnamese, English) pair. Taken from the apps' code: Fx.kt, NoiseReduction.kt, Model.kt, Mattes.kt."""

MASKS = [  # picture in assets/shots, name, text, alt
    ("mask-qualifier.webp", ("Qualifier: chọn theo màu", "Qualifier: select by colour"),
     ("Chọn một dải Hue, Saturation, Luma. Làm sạch vùng chọn bằng Soften, Denoise, Blur, Clean Black và Clean White.",
      "Pick a range of hue, saturation and luma. Clean the selection with Soften, Denoise, Blur, Clean Black and Clean White."),
     ("Chiếc quần đỏ được chọn riêng, nửa phải đã đổi sang xanh", "Red trousers selected on their own; on the right half they are now blue")),
    ("mask-window.webp", ("Window elip và chữ nhật", "Ellipse and rectangle windows"),
     ("Kéo, đổi cỡ, xoay ngay trên hình. Chỉnh độ mềm của biên, hoặc đảo vùng để chỉnh phần bên ngoài.",
      "Move, resize and rotate on the picture. Set how soft the edge is, or invert it to grade what is outside."),
     ("Window elip quanh người và chú chó, phần ngoài tối lại", "An ellipse window around a person and a dog, with the rest darker")),
    ("mask-gradient.webp", ("Window gradient", "Gradient window"),
     ("Hạ sáng và phủ màu cho bầu trời, chuyển dần về phía chân trời như kính lọc GND.",
      "Bring the sky down and colour it, easing off towards the horizon like a graduated ND filter."),
     ("Nửa trái chưa chỉnh trời, nửa phải trời đã đậm màu nhờ gradient", "Left: the sky as it was. Right: a richer sky with a gradient window")),
    ("mask-pen.webp", ("Bút vẽ", "Pen"),
     ("Đặt từng điểm quanh vật có hình dạng bất kỳ, nối bằng đường thẳng hoặc đường cong mượt.",
      "Place points around any shape and join them with straight lines or smooth curves."),
     ("Đường bút quanh ba toà nhà, bên trong được nâng sáng", "A pen shape around three towers, lifted inside")),
    ("mask-track.webp", ("Track: bám theo chủ thể", "Track: follow the subject"),
     ("Track tới hoặc lùi từ playhead. Window dời, đổi cỡ và xoay theo chủ thể qua từng khung hình.",
      "Track forward or back from the playhead. The window moves, scales and rotates with the subject, frame by frame."),
     ("Window bám theo một chiếc xe trắng, vệt cam là đường đi của xe", "A window following a white car; the orange line is its path")),
    ("mask-ai.webp", ("Tách nền bằng AI", "AI background removal"),
     ("Tách người, tách chủ thể, hoặc tự vẽ lên thứ cần giữ để AI bám theo suốt clip. Nền có thể xoá, thay màu hoặc làm mờ.",
      "Cut out people or the main subject, or draw on what to keep and let the AI follow it. Remove the background, fill it or blur it."),
     ("Người và chú chó giữ nguyên, nền phía sau được làm mờ và hạ sáng", "The person and the dog stay as they are; the background is blurred and darker")),
]
MASK_NOTE = ("Qualifier và window dùng chung được trong một node, và giới hạn được cả node hiệu ứng. Hình minh hoạ được dựng từ clip của CineApps; phần tách nền dùng đúng mô hình AI của CineHue PC.",
             "A qualifier and a window can work together in one node, and they can limit effect nodes too. Illustrations made from CineApps clips; the cut-out uses the same AI model as CineHue PC.")

FX = [  # group, [(name, text)]
    (("Phim và ống kính", "Film and lens"), [
        ("Film Look Creator", ("Trọn bộ chất phim: màu, halation, bloom, hạt, vignette, rung khung", "A whole film look: colour, halation, bloom, grain, vignette, gate weave")),
        ("Lens Look", ("Tám chất ống kính và phim, chọn một chạm: vệt anamorphic, quầng sáng, rìa mềm, hạt", "Eight lens and film looks in one tap: anamorphic streaks, halos, soft edges, grain")),
        ("Halation", ("Quầng đỏ cam quanh vùng sáng", "Red-orange halos around highlights")),
        ("Film Grain", ("Hạt phim động, chỉnh riêng vùng tối, trung, sáng", "Moving film grain, set for shadows, midtones and highlights")),
        ("Glow / Soft Glow", ("Vùng sáng toả ra, đậm hoặc mềm", "Highlights that glow, strong or soft")),
        ("Mist / Diffusion", ("Ánh sáng loang như gắn kính mist", "Spreading light, as with a mist filter")),
        ("Chromatic Aberration", ("Viền màu ở rìa khung kiểu ống kính cổ", "Colour fringes at the edges, like a vintage lens")),
        ("Vignette", ("Tối dần bốn góc", "Darker corners")),
    ]),
    (("Ánh sáng", "Light"), [
        ("Light Rays", ("Tia sáng toả ra từ vùng sáng của hình", "Rays spreading from the bright parts of the picture")),
        ("Lens Flare", ("Loé sáng, ghost và vệt anamorphic", "Flare, ghosts and an anamorphic streak")),
        ("Relight", ("Đặt một nguồn sáng ảo vào cảnh", "Place a virtual light in the scene")),
    ]),
    (("Da và chân dung", "Skin and portraits"), [
        ("Face Refinement", ("AI tự bám khuôn mặt: mịn da, sáng mắt, hồng môi", "AI follows the face: smoother skin, brighter eyes, fuller lip colour")),
        ("Beauty", ("Mịn da mà vẫn giữ kết cấu lỗ chân lông", "Smooth skin that keeps its pores")),
    ]),
    (("Màu", "Colour"), [
        ("Color Space Transform", ("Đổi không gian màu và gamma, có tone mapping", "Convert colour space and gamma, with tone mapping")),
        ("Gamut Mapping", ("Kéo màu neon, LED quá rực về trong gamut", "Bring harsh neon and LED colours back into gamut")),
        ("Color Compressor", ("Gom các màu gần nhau về một tông, hợp để đều màu da", "Pull similar colours to one tone, good for even skin")),
        ("DCTL", ("Chạy file .dctl của riêng bạn", "Run your own .dctl files")),
    ]),
    (("Làm mờ và che", "Blur and hide"), [
        ("Blur", ("Mờ đều, theo hướng, zoom hoặc xoay", "Even, directional, zoom or spin blur")),
        ("Radial Blur", ("Mờ toả quanh một tâm, giữ nét vùng giữa", "Blur around a point, with a sharp centre")),
        ("Mosaic", ("Che mặt, biển số; dùng với track để bám theo", "Hide faces and number plates; track it to follow them")),
    ]),
    (("Sửa lỗi và hoàn thiện", "Repair and finishing"), [
        ("Noise Reduction", ("Khử nhiễu theo thời gian (có bù chuyển động) và không gian", "Temporal (motion-compensated) and spatial noise reduction")),
        ("Sharpen / Texture Pop", ("Tăng nét và làm nổi chi tiết bề mặt", "Sharpen and bring out surface detail")),
        ("Deflicker", ("Khử chớp do đèn LED, huỳnh quang, time-lapse", "Remove flicker from LEDs, fluorescents and time-lapse")),
        ("Chromatic Aberration Removal", ("Khử viền tím, xanh lá ở cạnh tương phản", "Remove purple and green fringes on hard edges")),
    ]),
]
FX_COUNT = sum(len(g[1]) for g in FX)

SPECIAL = [  # the phone app
    (("Khớp màu giữa các clip", "Match colour between clips"), ("Đưa màu clip này về gần một clip mẫu, chỉnh được mức khớp.", "Bring a clip close to a reference clip and set how much.")),
    (("8 đường cong", "8 curves"), ("Luma, Red, Green, Blue, Hue vs Sat, Hue vs Hue, Hue vs Luma, Luma vs Sat.", "Luma, Red, Green, Blue, Hue vs Sat, Hue vs Hue, Hue vs Luma, Luma vs Sat.")),
    (("Preset cả cây node", "Node tree presets"), ("Lưu, áp cho clip khác, xuất ra file kèm LUT để chia sẻ.", "Save them, apply them to other clips, export them with their LUTs.")),
    (("Phụ đề tự động", "Automatic captions"), ("Nhận dạng tiếng Việt và tiếng Anh ngay trên máy, sửa được từng câu.", "Vietnamese and English speech recognised on the phone; edit every line.")),
    (("Chroma key", "Chroma key"), ("Bỏ phông xanh và ghép nền mới từ track bên dưới.", "Remove a green screen and show the track below.")),
    (("Tua ngược và dừng hình", "Reverse and freeze frame"), ("Đảo cả hình lẫn tiếng; giữ một khung hình 2 giây tại playhead.", "Reverse picture and sound; hold a frame for 2 seconds at the playhead.")),
    (("Lồng tiếng và ducking", "Voice-over and ducking"), ("Thu giọng theo hình; nhạc tự nhỏ lại khi có lời.", "Record to picture; music dips under speech.")),
    (("Làm tiếp trên PC", "Carry on with a PC"), ("Sao lưu dự án thành file .cinehue để mở trong CineHue PC.", "Back a project up as a .cinehue file and open it in CineHue PC.")),
]
