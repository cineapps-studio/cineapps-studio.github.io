"""English text of cinehue-pc/index.html. build.py swaps each Vietnamese string for its English one and
stops if any Vietnamese is left, so a change on the Vietnamese page must be followed here."""
import re

import hue_tools

PAIRS = [l.split(" ||| ") for l in r'''
<html lang="vi"> ||| <html lang="en">
CineHue PC – Chỉnh màu bằng node trên Windows ||| CineHue PC – Node-based colour grading on Windows
Trang giới thiệu và bán CineHue PC, phần mềm chỉnh màu và dựng video cho Windows của CineApps. Khách kéo thử bánh xe màu, bật tắt node trên video S-Log3 thật và kéo vạch so sánh trước sau của bốn cảnh ngay trong trang, rồi xem tính năng, cấu hình, hỏi đáp và cách đăng ký mua. Nền xám than kiểu phòng chỉnh màu. ||| Product page for CineHue PC, the CineApps colour grading and video editing software for Windows. Visitors try the colour wheels and nodes on real S-Log3 video, compare four shots before and after, then read features, requirements, FAQ and how to register. Charcoal, grading-room look.
CineHue PC: chỉnh màu bằng node và dựng video trên Windows 10/11. Scope màu, phụ đề tự động, mở tiếp dự án từ điện thoại, xuất H.264, HEVC, ProRes và DNxHR. ||| CineHue PC: node-based grading and video editing on Windows 10/11. Colour scopes, automatic captions, phone projects, and H.264, HEVC, ProRes and DNxHR export.
Chỉnh màu trong Log và dựng video trên Windows. Mở tiếp dự án từ điện thoại. ||| Grade in Log and edit video on Windows. Carry on with projects from your phone.
Phần mềm chỉnh màu bằng node và dựng video cho Windows. ||| Node-based colour grading and video editing software for Windows.
Các phần ||| Sections
<a href="#sosanh">Trước và sau</a> ||| <a href="#sosanh">Before and after</a>
<a href="#mau">Chỉnh màu</a> ||| <a href="#mau">Grading</a>
<a href="#fx">Hiệu ứng</a> ||| <a href="#fx">Effects</a>
<a href="#dung">Dựng phim</a> ||| <a href="#dung">Editing</a>
<a href="#dienthoai">Điện thoại và PC</a> ||| <a href="#dienthoai">Phone and PC</a>
<a href="#chucnang">Chức năng</a> ||| <a href="#chucnang">Features</a>
<a href="#hoidap">Hỏi đáp</a> ||| <a href="#hoidap">FAQ</a>
<a class="lang" href="../en/cinehue-pc/" hreflang="en" lang="en">English</a> ||| <a class="lang" href="../../cinehue-pc/" hreflang="vi" lang="vi">Tiếng Việt</a>
href="#mua">Đăng ký mua</a> ||| href="#mua">Register</a>
<h1>Chỉnh màu bằng node trên máy tính Windows</h1> ||| <h1>Node-based colour grading on your Windows PC</h1>
CineHue PC là phần mềm chỉnh màu và dựng video của CineApps. Mở tiếp dự án từ điện thoại, hoặc bắt đầu từ footage và ảnh RAW trên máy. ||| CineHue PC is colour grading and video editing software by CineApps. Carry on with a project from your phone, or start from the footage and RAW photos on your computer.
Xem trước và sau ||| See before and after
Người dắt chó trong công viên ven đường, đã chỉnh màu ||| Someone walking a dog in a roadside park, graded
Trang Color của CineHue PC, bản chạy thử ||| The CineHue PC Color page, try it here
Sài Gòn sáng sớm<small>1920 ||| Saigon, early morning<small>1920
Mặc định<svg ||| Standard<svg
>Xuất video</span> ||| >Export</span>
<b>Xem trước</b> ||| <b>Viewer</b>
<b>Node</b> ||| <b>Nodes</b>
<b>Dải clip</b> ||| <b>Clips</b>
<b>Bảng màu</b> ||| <b>Palettes</b>
ĐANG TẮT MÀU ||| GRADE BYPASSED
>Gốc</span> ||| >Original</span>
"Về đầu" ||| "To start"
"Lùi 1 hình" ||| "Back one frame"
"Tới 1 hình" ||| "Forward one frame"
"Về cuối" ||| "To end"
"Đặt lại node" ||| "Reset node"
"Tắt toàn bộ màu để so sánh" ||| "Bypass all grades to compare"
id="play" aria-label="Dừng" ||| id="play" aria-label="Pause"
Scope đo đúng hình đang hiện ||| A scope measuring the picture shown
<span>Sẵn sàng</span> ||| <span>Ready</span>
</svg>Dựng</b> ||| </svg>Edit</b>
</svg>Màu</b> ||| </svg>Color</b>
</svg>Xuất</b> ||| </svg>Export</b>
Trang Color của CineHue PC dựng lại theo giao diện thật và chạy ngay trong trình duyệt: chọn node, kéo bánh xe màu, uốn đường cong, tắt từng node, đổi clip, xem scope. Hình là clip S-Log3 8-bit thật của CineApps, chỉnh trong Log, node LUT ở cuối chuyển sang Rec.709. App thật có đầy đủ công cụ hơn. ||| The CineHue PC Color page, rebuilt from the real interface and running in your browser: pick a node, drag the colour wheels, bend the curves, switch nodes off, change clips and watch the scopes. The picture is real 8-bit S-Log3 footage from CineApps, graded in Log, with a LUT node converting to Rec.709 at the end. The real app has the full set of tools.
Năm scope màu ||| Five colour scopes
Waveform, RGB Parade, Vectorscope có vạch màu da, Histogram và CIE. Đo đúng hình đang hiện, kể cả khi đang phát. ||| Waveform, RGB Parade, Vectorscope with a skin tone line, Histogram and CIE. They measure the picture on screen, also during playback.
'Khớp & Xuất' ||| 'Match & Export'
'Tương phản' ||| 'Tone'
t.push('Bánh xe') ||| t.push('Wheels')
'Vùng chọn' ||| 'Key'
Bật hoặc tắt node ||| Node on or off:
Trình duyệt này không bật WebGL nên không chỉnh màu trực tiếp được. ||| WebGL is off in this browser, so live grading is not available.
<b>ÁNH SÁNG</b> ||| <b>LIGHT</b>
Quầng đỏ cam quanh vùng sáng như phim nhựa. ||| A red-orange halo around bright areas, as on film stock.
<div class="gt">Vùng sáng</div> ||| <div class="gt">Highlights</div>
<div class="gt">Quầng</div> ||| <div class="gt">Halo</div>
<div class="gt">Màu</div> ||| <div class="gt">Colour</div>
${w}, độ sáng ||| ${w}, luminance
Đồ thị đường cong ||| Curve graph
Bấm lên đường cong để thêm điểm, kéo để chỉnh. Chuột phải để xoá điểm, bấm đúp để đặt lại. ||| Click the curve to add a point and drag to move it. Right-click removes a point, double-click resets.
Vùng màu:  ||| Range: 
Chấm lên hình để chọn vùng theo màu, rồi node chỉ chỉnh trong vùng đó. Bản mô phỏng này không có phần chọn vùng. ||| Click the picture to select by colour, and the node grades only that selection. This web version leaves the picker out.
['Elip','Chữ nhật','Gradient','Bút vẽ'] ||| ['Circle','Linear box','Gradient','Pen']
Node này chỉ chỉnh trong vùng gradient ở nền trời. Kéo bánh xe Global hoặc thanh Exposure bên trái để đổi màu trời. ||| This node only grades inside a gradient on the sky. Drag the Global wheel or the Exposure slider on the left to change it.
Vẽ vùng ngay trên hình, có Track bám theo chủ thể. Xem hình thật ở mục Masking bên dưới. ||| Draw the shape on the picture, and Track follows the subject. See real pictures under Masking below.
LUT đầu vào (Log → Rec.709) ||| Input LUT (Log → Rec.709)
Không dùng ||| None
Khớp màu giữa các clip, chép cả cây node sang clip khác, xuất LUT .cube và lưu preset node. ||| Match colour between clips, copy the whole node tree to another clip, export a .cube LUT and save node presets.
S-Log3 gốc ||| Original S-Log3
Cao ốc buổi sáng ||| Towers in the morning
Nắng ấm, trời trong ||| Warm sun, clear sky
Cụm cao ốc và toà nhà vàng dưới trời nhiều mây ||| A group of towers and a yellow building under a cloudy sky
Đã chỉnh</em> ||| Graded</em>
Kéo để so sánh trước và sau ||| Drag to compare before and after
Từ S-Log3 xám tới khung hình có không khí ||| From flat S-Log3 to a frame with atmosphere
type="button">Dừng video</button> ||| type="button">Pause video</button>
Mỗi quyết định về màu nằm ở một node riêng ||| Every colour decision gets its own node
Mỗi node có hình xem trước tại đúng bước đó. Chỉnh trong Log trước, đặt node chuyển Rec.709 ở cuối để giữ trọn vùng sáng và vùng tối. ||| Each node shows the picture at that step. Grade in Log first and convert to Rec.709 in the last node, so highlights and shadows stay intact.
Primaries, đường cong, HSL ||| Primaries, curves, HSL
Bánh xe Shadows, Midtones, Highlights và Global, hoặc dạng thanh. Đường cong và HSL cho từng vùng màu. ||| Shadows, Midtones, Highlights and Global as wheels or bars. Curves, and HSL for each range of colour.
LUT và Log ||| LUTs and Log
Có sẵn LUT cho S-Log3, LogC3, LogC4, V-Log và F-Log2. Nhập .cube của bạn, xuất LUT .cube 33 hoặc 65 điểm. ||| Built-in LUTs for S-Log3, LogC3, LogC4, V-Log and F-Log2. Import your own .cube files and export 33- or 65-point .cube LUTs.
Khớp màu giữa các clip ||| Match colour between clips
Đưa màu của clip này về gần clip kia, hoặc chép cả cây node sang cảnh quay cùng điều kiện sáng. ||| Bring one clip close to another, or copy the whole node tree to shots in the same light.
Xem riêng clip đang chỉnh ||| See only the clip you are grading
Tạm bỏ các lớp khác, chuyển động và blend khỏi khung xem để nhìn rõ màu. Bản xuất không đổi. ||| Hide other layers, motion and blending in the viewer to judge colour clearly. The export does not change.
DCTL của bạn ||| Your own DCTLs
Chạy file .dctl riêng ngay trong node, dùng chung với các công cụ còn lại. ||| Run your own .dctl files in a node, alongside every other tool.
Chọn một hiệu ứng rồi kéo vạch trắng. Qualifier và window giới hạn được vùng áp dụng. ||| Pick an effect and drag the white line. Qualifiers and windows can limit where it applies.
Dòng kênh với tia nắng, hiệu ứng Light Rays ||| A canal with sunbeams, Light Rays effect
Cùng khung hình, chưa có hiệu ứng ||| The same frame without the effect
Chưa có hiệu ứng ||| No effect
Kéo để so sánh khi có và không có hiệu ứng ||| Drag to compare with and without the effect
Hình được dựng bằng chính công thức hiệu ứng trong mã nguồn CineHue, cường độ tăng nhẹ để dễ thấy. ||| Rendered with the effect formulas from CineHue’s own code, slightly stronger so they are easy to see.
Dựng xong phim mà không phải đổi phần mềm ||| Finish the edit without changing software
Bốn trang Media, Edit, Color, Export. Bố cục tự đổi theo dự án ngang hay dọc 9:16, và bạn kéo từng ô tới chỗ mình muốn. ||| Four pages: Media, Edit, Color, Export. The layout adapts to landscape or 9:16 vertical projects, and you can drag every panel where you want it.
Minh hoạ timeline: track chữ, hai track hình, track giọng và track nhạc; vạch xanh trên thước là đoạn đã dựng sẵn, vạch đỏ là đoạn chưa dựng ||| Timeline illustration: a title track, two video tracks, a voice track and a music track; the green line on the ruler is rendered, the red line is not
Chữ: Sài Gòn sáng sớm ||| Title: Saigon, early morning
Lớp chỉnh màu</span> ||| Adjustment layer</span>
>Cảnh 01< ||| >Shot 01<
>Cảnh 02< ||| >Shot 02<
>Cảnh 03< ||| >Shot 03<
>Lồng tiếng< ||| >Voice-over<
>Nhạc nền< ||| >Music<
Cắt ghép nhiều track ||| Multi-track editing
Kéo thả có hít, cắt dồn, đổi tốc độ và speed ramp mà vẫn giữ cao độ tiếng. ||| Drag with snapping, ripple trim, speed changes and speed ramps that keep the pitch of the sound.
Chữ, chuyển cảnh, keyframe ||| Titles, transitions, keyframes
Chữ có hiệu ứng, chroma key, blend, lớp chỉnh màu; keyframe kéo thẳng trên timeline. ||| Animated titles, chroma key, blending, adjustment layers, and keyframes you drag on the timeline.
Thu giọng theo hình ||| Record voice to picture
Đếm 3-2-1 rồi thu micro trong lúc video chạy. Bản thu nằm khớp trên track giọng. ||| A 3-2-1 count, then the microphone records while the video plays. The take lands in place on the voice track.
<h3>Chống rung</h3> ||| <h3>Stabilisation</h3>
Phân tích ngay trên PC, chọn Mượt để giữ chuyển động hoặc Khoá máy như đặt chân máy. ||| Analysed on your PC. Choose Smooth to keep the movement, or Tripod for a locked-off shot.
<h3>Phụ đề tự động</h3> ||| <h3>Automatic captions</h3>
Nhận dạng tiếng Việt và tiếng Anh ngay trên máy. Mỗi câu thành một clip chữ sửa được. ||| Vietnamese and English speech, recognised on your PC. Each sentence becomes a title clip you can edit.
<h3>Tua ngược</h3> ||| <h3>Reverse</h3>
Đảo chiều cả hình lẫn tiếng. Bấm lần nữa để trở về như cũ. ||| Play picture and sound backwards. Press again to go back.
<h3>Dừng hình</h3> ||| <h3>Freeze frame</h3>
Giữ khung hình tại playhead trong 2 giây, phần phía sau tự dời theo. ||| Hold the frame at the playhead for 2 seconds. What follows moves along.
Khung hình tự nhập ||| Custom frame size
Gõ kích thước bạn cần khi tạo dự án hoặc khi xuất. Lệch tỉ lệ thì thêm viền đen, hình không méo. ||| Type the size you need for a project or an export. A different shape gets black bars, never a stretched picture.
aria-label="Phím tắt" ||| aria-label="Shortcuts"
tua và phát ||| shuttle and play
dao cắt ||| blade
cắt dồn đầu, đuôi ||| ripple trim start, end
cắt tại playhead ||| cut at playhead
thêm node ||| add node
so với bản gốc ||| compare with original
Bảng phím đầy đủ có sẵn trong app. ||| The full shortcut list is in the app.
Mở thẳng file RAW từ máy ảnh ||| Open RAW files straight from the camera
Chỉnh phơi sáng, nhiệt độ màu, tint và vùng cháy trên dữ liệu gốc, trước khi ảnh vào chuỗi node. ||| Set exposure, colour temperature, tint and highlight recovery on the original data, before the picture reaches the nodes.
<b>Ảnh RAW</b> ||| <b>RAW photos</b>
CinemaDNG và chuỗi ảnh RAW ||| CinemaDNG and RAW sequences
Ghép thành video ProRes 422 HQ 10-bit để dựng và tua mượt, file gốc giữ nguyên ||| Turned into 10-bit ProRes 422 HQ video that cuts and plays smoothly; the originals stay as they are
<b>Chưa hỗ trợ</b>BRAW, R3D và ARRIRAW ||| <b>Not supported yet</b>BRAW, R3D and ARRIRAW
Bắt đầu trên điện thoại, hoàn thiện trên PC ||| Start on the phone, finish on the PC
Sao lưu dự án trên điện thoại ||| Back up the project on your phone
CineHue Android gói dự án thành một file .cinehue. ||| CineHue for Android packs the project into one .cinehue file.
Mở đúng dự án đó trên PC ||| Open the same project on the PC
Timeline, node và window được đọc lại. Phần chỉnh màu dùng chung công thức với bản điện thoại. ||| The timeline, nodes and windows are read back. Grading uses the same formulas as the phone.
Mang ngược về máy ||| Take it back
Lưu lại rồi mở tiếp trên điện thoại khi cần. ||| Save it and carry on with it on the phone when you need to.
Minh hoạ dự án mở trong trang Color của CineHue PC ||| Illustration of a street project open in CineHue PC
Ảnh chụp màn hình thật của CineHue trên điện thoại ||| A real screenshot of CineHue on a phone
Card đồ hoạ làm phần nặng ||| The graphics card does the heavy lifting
Khi driver hỗ trợ, hình ở lại trên card từ lúc giải mã tới lúc chỉnh màu, không phải chép qua lại bộ nhớ máy. ||| When the driver supports it, the picture stays on the card from decoding to grading, with no copying back and forth through memory.
File gốc</b><span>Video trên ổ của bạn ||| Source file</b><span>Video on your drive
<b>Giải mã</b><span>Trên card ||| <b>Decode</b><span>On the card
<b>Chỉnh màu</b><span>Trên card ||| <b>Grade</b><span>On the card
Xuất video</b><span>H.264 hoặc HEVC trên card ||| Export</b><span>H.264 or HEVC on the card
Ngừng tay 2 giây, app tự dựng sẵn đoạn nặng rồi phát từ ổ đĩa. ||| Pause for 2 seconds and the app renders the heavy parts, then plays them from disk.
Phát 1/1, 1/2, 1/4 ||| Playback at 1/1, 1/2, 1/4
Giảm nét khi phát cho mượt. Dừng lại là nét đủ, bản xuất không đổi. ||| Lower resolution while playing, for smoothness. Full sharpness when paused, and the export does not change.
<h3>Proxy 720p</h3> ||| <h3>720p proxies</h3>
Tự tạo cho video lớn hơn 1080p khi bật. Trang Color luôn dùng file gốc. ||| Made automatically for video above 1080p when turned on. The Color page always uses the original.
Không có card phù hợp ||| No suitable card?
App chuyển sang xuất H.264 bằng bộ xử lý. ||| The app exports H.264 on the processor instead.
Xuất cho mạng xã hội, hậu kỳ và truyền hình ||| Export for social media, post-production and broadcast
Các định dạng từ 10-bit trở lên được dựng từ hình 16-bit. Tốc độ từ 23.976 đến 60 hình/giây. ||| Formats of 10 bits and more are rendered from a 16-bit picture. Frame rates from 23.976 to 60 fps.
<b>Chia sẻ</b> ||| <b>Sharing</b>
Phim và hậu kỳ</b>ProRes từ Proxy đến 4444 XQ, DNxHR từ LB đến 444, CineForm đến 12-bit, FFV1 đến 16-bit, không nén 10 và 16-bit ||| Film and post</b>ProRes from Proxy to 4444 XQ, DNxHR from LB to 444, CineForm up to 12-bit, FFV1 up to 16-bit, uncompressed 10 and 16-bit
HDR</b>HLG hoặc HDR10 (PQ) bằng HEVC 10-bit, AV1 hoặc ProRes; MaxCLL và MaxFALL đo từ chính phim của bạn</li><li><b>Truyền hình</b>MXF MPEG-2 4:2:2 50 Mbit/s, 1080p, 1080i hoặc 720p ||| HDR</b>HLG or HDR10 (PQ) in 10-bit HEVC, AV1 or ProRes, with MaxCLL and MaxFALL measured from your own film</li><li><b>Broadcast</b>MXF MPEG-2 4:2:2 50 Mbit/s, 1080p, 1080i or 720p
Dãy ảnh và âm thanh</b>DPX, TIFF và PNG đến 16-bit, WAV 24-bit ||| Image sequences and sound</b>DPX, TIFF and PNG up to 16-bit, 24-bit WAV
Chưa có</b>DCP, AVC-Intra và khung xem HDR ||| Not yet</b>DCP, AVC-Intra and an HDR viewer
Ống hút màu cho qualifier, vùng chọn hiện màu đỏ ||| Eyedropper for the qualifier, with the selection shown in red
H.264, H.265/HEVC 8 hoặc 10-bit, AV1</li> ||| H.264, 8 or 10-bit H.265/HEVC, AV1</li>
<h3>Chọn nhiều clip</h3> ||| <h3>Select many clips</h3>
Kéo khung hoặc Ctrl + bấm để dời, chép, xoá cả nhóm. Hình và tiếng liên kết luôn đi cùng nhau. ||| Drag a box or Ctrl + click, then move, copy or delete the group. Linked picture and sound stay together.
<h3>Không gian làm việc của bạn</h3> ||| <h3>Your own workspace</h3>
Kéo, ghép và đổi cỡ từng ô, rồi lưu thành bố cục riêng để gọi lại. ||| Drag, tab and resize every panel, then save the layout and bring it back any time.
<h3>Căn khung chính xác</h3> ||| <h3>Precise framing</h3>
Thước, đường gióng, lưới một phần ba và vùng an toàn cho TikTok, Reels, Shorts. ||| Rulers, guides, a thirds grid and safe areas for TikTok, Reels and Shorts.
Gom dự án, video, LUT và font vào một file để mang sang máy khác. ||| Packs the project, video, LUTs and fonts into one file to take to another computer.
Toàn bộ chức năng ||| Every feature
<h3>Chỉnh màu</h3> ||| <h3>Grading</h3>
Cây node nhiều hàng, đổi tên, tắt, đặt lại từng node ||| Multi-row node tree; rename, disable or reset each node
Primaries dạng bánh xe hoặc thanh ||| Primaries as wheels or bars
HSL cho 8 vùng màu ||| HSL for 8 colour ranges
Qualifier, window elip, chữ nhật, gradient, bút vẽ ||| Qualifier; ellipse, rectangle, gradient and pen windows
Track window tới và lùi ||| Track windows forward and back
Khớp màu theo clip mẫu ||| Match colour to a reference clip
Dán màu cho mọi clip, lấy màu clip trước ||| Paste a grade to every clip, or take the previous clip’s
Preset cả cây node, nhập và xuất ra file ||| Node tree presets, imported and exported as files
<h3>Dựng phim</h3> ||| <h3>Editing</h3>
Nhiều track hình và tiếng, có hít ||| Multiple video and audio tracks with snapping
Cắt, xoá dồn, nhân đôi, đặt mốc</li><li>Chọn nhiều clip, dời và chép cả nhóm ||| Cut, ripple delete, duplicate, markers</li><li>Select many clips; move and copy them together
<li>Đổi tốc độ và speed ramp</li> ||| <li>Speed changes and speed ramps</li>
<li>Tua ngược và dừng hình</li> ||| <li>Reverse and freeze frame</li>
10 chuyển cảnh: ||| 10 transitions:
Keyframe vị trí, tỉ lệ, xoay, độ mờ ||| Keyframes for position, scale, rotation and opacity
Chế độ hoà trộn, lớp chỉnh màu ||| Blend modes and adjustment layers
Chroma key và tách nền AI ||| Chroma key and AI background removal
Chống rung Mượt hoặc Khoá máy ||| Smooth or Tripod stabilisation
Chữ và âm thanh ||| Titles and sound
11 mẫu chữ, dùng font riêng của bạn ||| 11 title styles, and your own fonts
Viền, bóng, phát sáng, nền chữ ||| Outline, shadow, glow and text background
Hiệu ứng vào, ra và lặp ||| In, out and loop animations
Phụ đề tự động tiếng Việt và tiếng Anh ||| Automatic captions in Vietnamese and English
Lồng tiếng theo hình, có đếm ngược ||| Voice-over to picture, with a countdown
Nhạc tự nhỏ lại khi có lời nói ||| Music that ducks under speech
Fade và keyframe âm lượng ||| Volume fades and keyframes
Tách tiếng khỏi hình ||| Detach sound from picture
Đổi tốc độ vẫn giữ cao độ ||| Speed changes that keep pitch
Media và xuất ||| Media and export
Kéo thả video, ảnh, nhạc vào cửa sổ ||| Drop video, photos and music into the window
Ảnh RAW và CinemaDNG ||| RAW photos and CinemaDNG
Mở và lưu dự án .cinehue của điện thoại ||| Open and save .cinehue projects from the phone
Bố cục ngang hoặc dọc ||| Landscape or portrait layout
Proxy 720p và render cache ||| 720p proxies and render cache
Xuất H.264, HEVC, AV1, ProRes, DNxHR ||| Export H.264, HEVC, AV1, ProRes, DNxHR
Dãy ảnh DPX, TIFF, PNG và tiếng WAV ||| DPX, TIFF and PNG sequences, WAV sound
Kích thước khung hình tự nhập ||| Custom frame sizes
Bốn mức chất lượng, hoặc tự đặt bitrate đến 400 Mbit/s</li><li>Độ sâu màu 8, 10, 12 và 16-bit</li><li>Project Bundle: gom dự án và mọi file vào một file</li><li>App tự báo và tự cài bản mới ||| Four quality levels, or your own bitrate up to 400 Mbit/s</li><li>8, 10, 12 and 16-bit colour depth</li><li>Project Bundle: the project and all its files in one file</li><li>The app finds and installs its own updates
Đăng ký mua CineHue PC ||| Register for CineHue PC
CineHue PC đang hoàn thiện trước ngày mở bán. Gửi email đăng ký, bạn sẽ nhận giá và link mua khi app sẵn sàng. ||| CineHue PC is being finished before it goes on sale. Send us an email and you will get the price and a link to buy when it is ready.
Bộ cài .msi, hoặc bản portable giải nén là chạy ||| An .msi installer, or a portable version you unzip and run
Giao diện tiếng Việt và tiếng Anh ||| Interface in English and Vietnamese
Video, ảnh và phân tích AI xử lý trên máy bạn ||| Video, photos and AI analysis stay on your PC
Sắp mở bán ||| On sale soon
Giá được công bố khi mở bán. ||| The price will be announced at launch.
?subject=%C4%90%C4%83ng%20k%C3%BD%20mua%20CineHue%20PC&body=Ch%C3%A0o%20CineApps%2C%20m%C3%ACnh%20mu%E1%BB%91n%20nh%E1%BA%ADn%20tin%20khi%20CineHue%20PC%20m%E1%BB%9F%20b%C3%A1n.%0A%0ACard%20%C4%91%E1%BB%93%20ho%E1%BA%A1%20c%E1%BB%A7a%20m%C3%ACnh%3A%20 ||| ?subject=CineHue%20PC%20registration&body=Hi%20CineApps%2C%20please%20tell%20me%20when%20CineHue%20PC%20goes%20on%20sale.%0A%0AMy%20graphics%20card%3A%20
Gửi email đăng ký ||| Register by email
Chép địa chỉ email ||| Copy the email address
Hoặc hỏi trong ||| Or ask in the
nhóm Facebook CineApps Crew ||| CineApps Crew Facebook group (in Vietnamese)
Máy của bạn chạy được không ||| Will it run on your PC?
Hệ điều hành ||| Operating system
Windows 10 hoặc 11, 64-bit ||| Windows 10 or 11, 64-bit
<dt>Card đồ hoạ</dt> ||| <dt>Graphics card</dt>
Hỗ trợ OpenGL 3.3, thường là máy từ khoảng 2012 trở lên, driver đã cập nhật ||| OpenGL 3.3, usually a PC from about 2012 or later, with an up-to-date driver
Xuất bằng card ||| Export on the card
NVIDIA (NVENC), Intel (Quick Sync), AMD và card khác qua Media Foundation ||| NVIDIA (NVENC), Intel (Quick Sync), AMD and others through Media Foundation
Định dạng xuất ||| Export formats
MP4, MOV, MXF, MKV, dãy ảnh và WAV; ||| MP4, MOV, MXF, MKV, image sequences and WAV;
xem danh sách ||| see the list
Chỉ cần khi cập nhật app và khi tải mô hình phụ đề lần đầu: 74 MB cho tiếng Việt, 41 MB cho tiếng Anh ||| Only for updates and the first caption model download: 74 MB for Vietnamese, 41 MB for English
Ổ đĩa ||| Disk
Render cache mặc định dùng tối đa 10 GB, đổi được trong app ||| The render cache uses up to 10 GB by default; you can change it in the app
<h2>Hỏi đáp</h2> ||| <h2>FAQ</h2>
Mua Pro trên điện thoại có dùng được bản PC không? ||| Does Pro on the phone include the PC version?
CineHue Pro trên Google Play và CineHue PC là hai sản phẩm riêng. Quyền lợi cho người đã mua Pro, nếu có, sẽ được công bố cùng giá bán. ||| CineHue Pro on Google Play and CineHue PC are separate products. Any benefit for Pro owners will be announced together with the price.
Có cần điện thoại hay bản Android để dùng không? ||| Do I need a phone or the Android app?
Không. Bạn tạo dự án mới trên PC và kéo thả video, ảnh, nhạc vào cửa sổ. File .cinehue chỉ cần khi muốn làm tiếp dự án giữa hai máy. ||| No. Create a project on the PC and drop video, photos and music into the window. You only need a .cinehue file to move a project between the two.
Windows báo “Windows protected your PC” khi cài thì sao? ||| What if Windows says “Windows protected your PC”?
App hiện chưa có chứng chỉ ký mã nên SmartScreen có thể cảnh báo. Chỉ cài file nhận trực tiếp từ CineApps, khi đó chọn More info rồi Run anyway. ||| The app has no code-signing certificate yet, so SmartScreen may warn you. Install only files you got directly from CineApps; then choose More info and Run anyway.
Video HDR có giữ được HDR không? ||| Does HDR video stay HDR?
Có, khi bạn chọn màu HDR cho dự án. Video Log, HLG, HDR10 và SDR được đưa về cùng một không gian HDR để chỉnh, rồi xuất HLG hoặc HDR10. HEVC 10-bit cần card NVIDIA hoặc Intel hỗ trợ; máy không có thì dùng AV1 hoặc ProRes. Khung xem vẫn hiện bản SDR. Trong dự án thường, video HDR được chuyển về Rec.709. ||| Yes, when you set the project’s colour to HDR. Log, HLG, HDR10 and SDR clips are brought into one HDR space for grading, then exported as HLG or HDR10. 10-bit HEVC needs an NVIDIA or Intel card that supports it; without one, use AV1 or ProRes. The viewer still shows an SDR version. In an ordinary project, HDR video is converted to Rec.709.
CineHue PC có gửi video của tôi đi đâu không? ||| Does CineHue PC send my video anywhere?
Không. Chỉnh màu, phân tích AI và phụ đề đều chạy trên máy bạn. App chỉ lên mạng để tải mô hình phụ đề khi bạn dùng lần đầu và để kiểm tra bản cập nhật. Xem <a href="../privacy/#pc-vi">chính sách quyền riêng tư</a>. ||| No. Grading, AI analysis and captions all run on your PC. The app goes online only to download the caption model the first time you use it and to check for updates. See the <a href="../privacy/#pc-en">privacy policy</a>.
Có bản cho macOS không? ||| Is there a macOS version?
Hiện chỉ có bản Windows. ||| Only Windows for now.
"https://cineapps-studio.github.io/"><img ||| "https://cineapps-studio.github.io/en/"><img
https://cineapps-studio.github.io/apps/cinehue/">CineHue cho Android ||| https://cineapps-studio.github.io/en/apps/cinehue/">CineHue for Android
privacy/#pc-vi">Quyền riêng tư ||| privacy/#pc-en">Privacy
Windows và tên các chuẩn, định dạng được nhắc tới thuộc về chủ sở hữu tương ứng. ||| Windows and the names of standards and formats mentioned belong to their owners.
MỞ BÁN: điền giá và link thanh toán rồi đổi open thành true ||| ON SALE: fill in the price and payment link, then set open to true
Mua CineHue PC ||| Buy CineHue PC
Đã chép ||| Copied
Hãy chép địa chỉ bên dưới ||| Copy the address below
Một mình trên cầu ||| Alone on the bridge
Hồng đào chuyển xanh, ngược sáng ||| Peach into blue, against the light
'Người đứng một mình trên cây cầu, nền trời vàng' ||| 'Someone alone on a bridge against a golden sky'
Dòng kênh buổi sáng ||| Morning canal
Vàng nắng sớm, xanh ô-liu ||| Early gold, olive green
'Dòng kênh, hàng cây và lan can trắng' ||| 'A canal, a row of trees and a white railing'
'Công viên' ||| 'The park'
Phim nhựa đậm, cam và xanh ngọc ||| Rich film, orange and teal
'Người dắt chó trong công viên ven đường' ||| 'Someone walking a dog in a roadside park'
Khu phố bên cầu ||| Streets by the bridge
Bạc hà và kem ||| Mint and cream
'Cây cầu và khu phố phía sau' ||| 'A bridge with the streets behind it'
'Dừng video':'Phát video' ||| 'Pause video':'Play video'
', đã chỉnh màu' ||| ', graded'
Tia nắng xuyên khung hình ||| Sunbeams across the frame
Quầng cam quanh vùng sáng ||| An orange halo around highlights
Vùng sáng loang mềm ||| Highlights that bloom softly
Ánh sáng loang như kính lọc ||| Light spreading like a filter
Nguồn sáng loé trong ống kính ||| A light flaring in the lens
Đặt thêm một nguồn sáng ||| Add a light source
Khung hình có hiệu ứng ${e[0]} ||| The frame with the ${e[0]} effect
play?'Dừng':'Phát' ||| play?'Pause':'Play'
Bánh xe màu ${w}, dùng phím mũi tên hoặc kéo ||| ${w} colour wheel; use the arrow keys or drag
FX node: <!--fxcount--> ||| FX nodes: <!--fxcount-->
hiệu ứng nằm ngay trong chuỗi node ||| effects, right in the node chain
Masking: chỉ chỉnh đúng chỗ cần chỉnh ||| Masking: grade only what needs it
Mỗi node có vùng chọn riêng. Chọn theo màu, khoanh bằng hình, tự vẽ, hoặc để AI tách giúp. ||| Every node has its own selection. Pick a colour, use a shape, draw it yourself, or let the AI cut it out.
8 đường cong: Luma, RGB, ||| 8 curves: Luma, RGB,
Đại lộ Sài Gòn lúc hoàng hôn, đã chỉnh màu ||| A Saigon avenue at dusk, graded
Hoàng hôn trên đại lộ ||| Dusk on the avenue
Trời kem, bóng xanh sâu ||| Creamy sky, deep blue shadows
'Đại lộ Sài Gòn lúc hoàng hôn, các toà nhà cao bên trái' ||| 'A Saigon avenue at dusk, with towers on the left'
Sáu cảnh quay ở Sài Gòn, từ sáng sớm tới hoàng hôn: mỗi cảnh một chất màu riêng. Kéo vạch trắng để xem trước và sau. ||| Six shots in Saigon, from early morning to dusk: a different look for each one. Drag the white line to see before and after.
Clip S-Log3 của CineApps. Cân bằng và chỉnh màu trong Log, chuyển sang Rec.709 ở bước cuối. Giữ nguyên hạt và chi tiết của máy, chỉ lọc nhẹ nhiễu màu. ||| CineApps S-Log3 clips. Balanced and graded in Log, converted to Rec.709 last. The camera’s grain and detail are kept, with only a light clean-up of colour noise.
'''.strip().split("\n")]

# masks and effect nodes: written once, in hue_tools.py
PAIRS += [[f'alt="{m[3][0]}"', f'alt="{m[3][1]}"'] for m in hue_tools.MASKS]
PAIRS += [[f"<h3>{m[1][0]}</h3><p>{m[2][0]}</p>", f"<h3>{m[1][1]}</h3><p>{m[2][1]}</p>"] for m in hue_tools.MASKS]
PAIRS += [[f"<h3>{g[0]}</h3><dl>", f"<h3>{g[1]}</h3><dl>"] for g, _ in hue_tools.FX]
PAIRS += [[f"<dt>{n}</dt><dd>{t[0]}</dd>", f"<dt>{n}</dt><dd>{t[1]}</dd>"] for _, r in hue_tools.FX for n, t in r]
PAIRS += [list(hue_tools.MASK_NOTE)]

VI = re.compile("[À-ỹĐđ]")


def translate(s):
    for a in PAIRS:
        assert len(a) == 2, a
    unused = []
    # comments first: they are for whoever edits the Vietnamese page
    s = re.sub(r"/\* (?!=).*?\*/", "", s)
    s = s.replace('canonical" href="https://cineapps-studio.github.io/cinehue-pc/', 'canonical" href="https://cineapps-studio.github.io/en/cinehue-pc/')
    s = s.replace('og:url" content="https://cineapps-studio.github.io/cinehue-pc/', 'og:url" content="https://cineapps-studio.github.io/en/cinehue-pc/')
    s = s.replace('"url":"https://cineapps-studio.github.io/cinehue-pc/"', '"url":"https://cineapps-studio.github.io/en/cinehue-pc/"')
    for vi, en in sorted(PAIRS, key=lambda p: -len(p[0])):
        if vi not in s:
            unused.append(vi)
        s = s.replace(vi, en)
    s = re.sub(r"<!--.*?-->", "", s, flags=re.S)
    s = re.sub(r"(?<![\w/.-])img/", "../../cinehue-pc/img/", s)
    s = s.replace("url(img/", "url(../../cinehue-pc/img/")
    s = s.replace('"../assets/', '"../../assets/').replace('"../privacy/', '"../../privacy/')
    left = [l.strip()[:160] for l in s.replace("Tiếng Việt", "").replace("Võ Tuấn Quốc", "").split("\n") if VI.search(l)]
    if left or unused:
        raise SystemExit("cinehue-pc: _src/pc_en.py is out of step.\nNot translated:\n  %s\nNot found on the page:\n  %s"
                         % ("\n  ".join(left), "\n  ".join(unused)))
    return s
