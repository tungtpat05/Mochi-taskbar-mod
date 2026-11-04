# BÁO CÁO PHÂN TÍCH TĨNH: MOCHI.EXE

**Đối tượng phân tích:** `D:\REA-reverse-ws\Mochi-taskbar\Mochi.exe`  
**Công cụ phân tích:** REA MCP Server (Provider: Ghidra 12.1.4, REA PE parsers, REA Artifact Graph)  
**Phương pháp:** Phân tích tĩnh thuần túy (Static Analysis only). Không thực thi tệp, không cài đặt, không sửa đổi tệp gốc.  
**Thời gian phân tích:** 02/11/2026  

---

## 1. TỔNG QUAN VÀ METADATA CỦA TỆP

### 1.1. Nhận dạng nhị phân và Hash
- **Đường dẫn tệp:** `D:\REA-reverse-ws\Mochi-taskbar\Mochi.exe`
- **Dung lượng tệp:** `63,741,032 bytes` (~60.79 MB)
- **Định dạng:** Portable Executable PE32+ (64-bit GUI Executable)
- **Kiến trúc vi xử lý:** `x86_64` (`IMAGE_FILE_MACHINE_AMD64` = 0x8664)
- **Mã băm SHA-256:** `7a7fc97177bbb6bc9feda8a02295e62c66d043d58a5f98511d2858ba0bd8395e`
- **Subsystem:** Windows GUI (`IMAGE_SUBSYSTEM_WINDOWS_GUI` = 2)
- **Import Hash (imphash):** `e3e80a143805ea18936c8f612e25d363` (thuật toán pefile MD5)
- **REA Evidence:**
  - `ev_aee8f13e22e5dd127911e7ef22593c3ba3efa0bd1469be37696ac9fd032126d6` (`binary_overview`)
  - `ev_c3949f6114d711e8836707489afdab85130481ebf4f69149bc6bf0bef8ab7897` (`inspect_pe_imports`)

### 1.2. Chữ ký số (Digital Signature)
- **Quan sát trực tiếp:** Thư mục bảo mật PE `IMAGE_DIRECTORY_ENTRY_SECURITY` (Certificate Table) **vắng mặt** (`table: null`, `entries: []`).
- **Kết luận:** Tệp thực thi **không có chữ ký số Authenticode** nhúng trong tệp PE.
- **REA Evidence:** `ev_7c0051ae579906e0fad39d66665daef7266228da41254fd404df89cad19bcc01` (`inspect_pe_certificates`).

### 1.3. Cấu hình bảo vệ (Load Config & Mitigations)
- **IMAGE_DIRECTORY_ENTRY_LOAD_CONFIG:** RVA `275824` (file offset `272752`), kích thước 320 bytes.
- **Security Cookie:** Hiện diện tại địa chỉ VA `0x140048040` (RVA `294976`, section `.data`). Khởi tạo bởi hàm `FUN_14000ea00`.
- **Control Flow Guard (CFG):** Bật (`IMAGE_GUARD_CF_INSTRUMENTED`, `IMAGE_GUARD_CF_FUNCTION_TABLE_PRESENT`). Bảng hàm gồm 65 hàm được bảo vệ; con trỏ dispatch tại `0x1400334e8`, con trỏ kiểm tra tại `0x1400334d8`.
- **ASLR / Relocations:** Có hỗ trợ ASLR; section `.reloc` hiện diện đầy đủ (RVA `0x14005d000` - `0x14005d800`).
- **Data Execution Prevention (DEP / NX):** Bật theo cờ `IMAGE_DLLCHARACTERISTICS_NX_COMPAT`.
- **TLS Table:** Không có (`tls: null`), không sử dụng TLS Callbacks.
- **REA Evidence:** `ev_9f71b06eb20319150d5de5b7ff5e60f6323642180f5d9e67516fdffb59e36540` (`inspect_pe_load_config`).

### 1.4. Application Manifest (Tài nguyên nhúng)
- Manifest XML được nhúng tại Resource Type 24 (RT_MANIFEST), ID 1, RVA `375716` (`0x5bbc4`), offset `348580`.
- **Nội dung manifest quan sát được:**
  - `requestedExecutionLevel level="asInvoker" uiAccess="false"`: Ứng dụng chạy với quyền hạn thông thường của người dùng, không đòi hỏi UAC Administrator.
  - `longPathAware`: `true` (hỗ trợ đường dẫn tệp dài > 260 ký tự).
  - Phụ thuộc Common-Controls phiên bản 6.0.0.0.
  - Hỗ trợ tương thích Windows 7, 8, 8.1, 10, 11 (GUID tương ứng).
- **REA Evidence:** `ev_994a357281b5feb2add5ec505a2362d75211f0d885137329335653c314b78372`, `ev_24e1f3133048dd4ef82ed03c2ab7ded152b757b9d104ebfa5e3730cb97f62615`.

---

## 2. PHÂN TÍCH KIẾN TRÚC VÀ BẢN CHẤT CỦA FILE

### 2.1. Xác định Native vs .NET
- **Quan sát trực tiếp:** Cờ `managed: false`. Thư mục COM/CLR Header (`IMAGE_DIRECTORY_ENTRY_COM_DESCRIPTOR`) hoàn toàn không tồn tại trong PE header.
- **Phần nhị phân PE:** Là mã máy x86-64 gốc (Native x86_64), được biên dịch bằng Microsoft Visual C/C++ (MSVC) với CRT động/tĩnh.
- **Bản chất thực sự của ứng dụng:** Đây là một gói **PyInstaller Onefile (Standalone Executable)** chứa runtime Python 3.14, thư viện đồ họa GUI Qt6 (`PySide6`), các module Windows API (`winrt`, `ctypes`) và toàn bộ mã nguồn bytecode Python của ứng dụng.

### 2.2. Phân bố Section PE và Vùng Overlay
Ghidra và REA ánh xạ cấu trúc bộ nhớ như sau:

| Tên Section | Bắt đầu (VA) | Kết thúc (VA) | Kích thước | Quyền hạn | Mục đích |
|---|---|---|---|---|---|
| **Headers** | `0x140000000` | `0x140000400` | 1,024 bytes | R | DOS & PE Headers |
| **.text** | `0x140001000` | `0x140033000` | 204,800 bytes | R-X | Mã máy thực thi (PyInstaller Bootloader) |
| **.rdata** | `0x140033000` | `0x140047a00` | 84,480 bytes | R | Dữ liệu chỉ đọc, chuỗi, bảng IAT |
| **.data** | `0x140048000` | `0x14004caf8` | 19,192 bytes | RW | Biến toàn cục, security cookie |
| **.pdata** | `0x14004d000` | `0x14004f800` | 10,240 bytes | R | Bảng xử lý ngoại lệ (Exception Directory) |
| **.fptable**| `0x140050000` | `0x140050200` | 512 bytes | RW | Bảng Guard function |
| **.rsrc** | `0x140051000` | `0x14005c200` | 45,568 bytes | R | Icons (7 định dạng) và Manifest |
| **.reloc** | `0x14005d000` | `0x14005d800` | 2,048 bytes | R | Bảng Base Relocations |
| **Overlay** | N/A (file offset `352,256` đến `63,741,032`) | Dung lượng: `63,388,776 bytes` (~60.45 MB) | N/A | Dữ liệu lưu trữ gói PyInstaller PKG Archive |

> [!IMPORTANT]
> Toàn bộ phần mã máy Native PE chỉ chiếm **352 KB** đầu tệp. Khoảng **63.4 MB** còn lại của tệp là phần **Overlay** đính kèm phía sau PE, chứa kho lưu trữ nén của PyInstaller.

### 2.3. Bóc tách Cấu trúc Gói PyInstaller (Overlay Analysis)
Tại cuối tệp (cách EOF 88 bytes, offset `63,740,944`), REA và phân tích nhị phân xác nhận cấu trúc Cookie chuẩn của PyInstaller:
- **Magic Cookie:** `b'MEI\x0c\x0b\x0a\x0b\x0e'` (đặc trưng PyInstaller v6+)
- **Package Length:** `63,388,776 bytes`
- **TOC Offset:** `63,372,112 bytes` (tính từ đầu gói tại file offset `352,256`)
- **TOC Length:** `16,576 bytes`
- **Python Version:** `314` (CPython 3.14)
- **Target Python DLL:** `python314.dll`
- **Nội dung kho lưu trữ (274 mục trong Table of Contents):**
  - **Scripts & Bootstraps:** `pyiboot01_bootstrap`, `pyi_rth_inspect`, `pyi_rth_pkgutil`, `pyi_rth_multiprocessing`, `pyi_rth_setuptools`, `pyi_rth_pyside6`, và script khởi động chính `run`.
  - **Runtime & Shared Libraries:** `python314.dll`, `MSVCP140.dll`, `VCRUNTIME140.dll`, `VCRUNTIME140_1.dll`, `opengl32sw.dll`.
  - **PySide6 / Qt6 Framework:** `Qt6Core.dll`, `Qt6Gui.dll`, `Qt6Widgets.dll`, `Qt6Network.dll`, `Qt6Qml.dll`, `Qt6Quick.dll`, `Qt6Svg.dll`, `Qt6Pdf.dll`, các plugin Qt (`platforms\qwindows.dll`, `imageformats`, `styles`).
  - **Windows Runtime (WinRT):** `winrt._winrt_windows_media_control.pyd`, `winrt._winrt_windows_foundation.pyd`.
  - **PYZ Archive (`PYZ.pyz`):** Chứa 748 module Python nén zlib, bao gồm toàn bộ gói mã nguồn của ứng dụng `pet.*`.

---

## 3. MỤC ĐÍCH XÁC NHẬN CỦA CHƯƠNG TRÌNH

Từ docstring và các chuỗi định danh được giải mã trực tiếp từ script `run.pyw` và các module `pet.*`:
> *"Start the desktop cat (no console window when launched with pythonw or as Mochi.exe)."*

**Mục đích xác nhận:**
`Mochi.exe` là một ứng dụng thú cưng ảo trên màn hình máy tính (**Desktop Pet / Virtual Cat** tên là **"Mochi"**), kết hợp các tính năng nhắc nhở làm việc và giải trí:
1. **Mô phỏng hành vi thú cưng:** Một chú mèo vẽ bằng đồ họa vector thời gian thực (`QPainter`), có khả năng đi lại trên thanh tác vụ (Taskbar), trèo lên cạnh các cửa sổ ứng dụng đang mở, đu bám vào viền cửa sổ, nhảy dù / đáp đất, phản ứng khi người dùng kéo thả (nắm gáy).
2. **Nhắc nhở sức khỏe & Pomodoro (`pet.routines`):** Đếm giờ tập trung (Pomodoro), nhắc nhở nghỉ mắt theo quy tắc 20-20-20 ("look at something 6 m away for 20 seconds"), nhắc vận động dãn cơ ("Stretch break"), nhắc uống nước ("Water time").
3. **Nhận biết trạng thái hệ thống (`pet.sense`):** Theo dõi mức âm thanh (audio level), trạng thái bật microphone/camera qua Windows Registry, pin, mức tải CPU, thời gian bàn phím không hoạt động (idle), bài hát đang phát (qua WinRT Media Control).
4. **Nhận thông báo cục bộ (`pet.notify`):** Mở một cổng webhook HTTP cục bộ (`127.0.0.1:47647/event`) để các công cụ ngoài (bot mail, Claude Code hook, script cá nhân) gửi thông báo dạng bong bóng hội thoại lên đầu chú mèo.
5. **Gửi tệp qua Telegram (`pet.telegram`):** Tính năng tùy chọn cho phép người dùng kéo thả tệp vào chú mèo để gửi tệp đến tài khoản Telegram được cấu hình trước.

---

## 4. BẢN ĐỒ CÁC LUỒNG CHỨC NĂNG CHÍNH (FUNCTIONAL FLOW MAP)

```mermaid
flowchart TD
    subgraph STAGE_1["Giai đoạn 1: Native PE Bootloader"]
        A["Điểm vào: entry (0x14000e770)"] --> B["Khởi tạo Cookie: FUN_14000ea00"]
        B --> C["CRT Startup: FUN_14000e5f0"]
        C --> D["wWinMain: FUN_140001000"]
        D --> E["PyInstaller Core: FUN_140004c60"]
    end

    subgraph STAGE_2["Giai đoạn 2: Giải nén & Kích hoạt Python"]
        E --> F["Quét tìm Cookie MEI: FUN_1400018f0"]
        F --> G["Tạo thư mục tạm %TEMP%/_MEIxxxxxx"]
        G --> H["Nạp python314.dll & CPython Runtime"]
        H --> I["Thiết lập biến môi trường _MEIPASS"]
        I --> J["Thực thi script khởi đầu: run.pyw"]
    end

    subgraph STAGE_3["Giai đoạn 3: Khởi động Ứng dụng Python"]
        J --> K["Kiểm tra thư mục %APPDATA%/Mochi & pet.log"]
        K --> L["pet.app:main()"]
        L --> M["Kiểm tra Single Instance (DesktopPetMochi)"]
        M --> N["Khởi tạo Qt Application (QGuiApplication)"]
        N --> O["Nạp cấu hình config.json & trạng thái mood.json"]
    end

    subgraph STAGE_4["Giai đoạn 4: Vòng lặp Nghiệp vụ Chính"]
        O --> P["pet.cat: Khởi tạo State Machine & Vật lý"]
        O --> Q["pet.art: Khởi tạo Vẽ Vector Procedural"]
        O --> R["pet.winscan: Quét Cửa sổ & Taskbar (ctypes Win32)"]
        O --> S["pet.uia: Thread quét phần tử UIA ngầm"]
        O --> T["pet.notify: Khởi động HTTP Server 127.0.0.1:47647"]
        O --> U["pet.routines: Kích hoạt Timer Nhắc nhở & Pomodoro"]
        O --> V["Tạo Khay hệ thống (System Tray Icon & Menu)"]
    end
```

---

## 5. CHI TIẾT TỪNG LUỒNG VÀ EVIDENCE KỸ THUẬT

### Luồng 1: Khởi động Native Bootloader đến WinMain
- **Điểm vào (`entry`):** Địa chỉ `0x14000e770`.
  - Gọi `FUN_14000ea00()`: Lấy `GetSystemTimeAsFileTime`, `GetCurrentThreadId`, `GetCurrentProcessId`, `QueryPerformanceCounter` để tạo Security Cookie `DAT_140048040`.
  - Gọi `FUN_14000e5f0()`: Khởi tạo SEH/CRT, gọi `_get_wide_winmain_command_line()` tại `0x140021428`, sau đó chuyển quyền điều khiển sang `FUN_140001000`.
- **Hàm `wWinMain` (`FUN_140001000`):**
  - Địa chỉ: `0x140001000`.
  - Thu nhận tham số `hInstance`, `pCmdLine`, `nCmdShow` và chuyển giao cho hàm nạp PyInstaller `FUN_140004c60`.
- **REA Evidence:** `ev_4b15522c30f530100d7d5a5eb39138cad8f6303104a715fd5b8511ec1a6243c8` (`entry`), `ev_3efb65cc1a9ca2ae06292d2bf60fe25ac02d85d6b79b6d010ed4f5a3c5dab08a` (`FUN_14000ea00`), `ev_7ea107f746cd7ef70d353ae13bc32538e07e9efe118297927ae2e7bac8a145d4` (`FUN_140001000`).

### Luồng 2: PyInstaller Archive & Trích xuất Runtime
- **Hàm xử lý chính:** `FUN_140004c60` (kích thước lớn, chứa logic Onefile).
  - Kiểm tra đặc quyền tiến trình bằng `OpenProcessToken` và `GetTokenInformation(TokenElevationType)`.
  - Mở file chính nó (`param_1 + 8`) ở chế độ `"rb"` qua `FUN_140005c30`.
  - Gọi `FUN_1400018f0`: Tìm kiếm magic cookie `0xe0b0a0b0c49454d` (`b'MEI\x0c\x0b\x0a\x0b\x0e'`) từ cuối tệp lên qua `fseek` / `fread`.
  - Đọc 88 bytes cookie để xác định vị trí đầu gói (`pkg_start = 352256`) và bảng mục lục (TOC).
  - Quản lý các biến môi trường kiểm soát:
    - `PYINSTALLER_RESET_ENVIRONMENT`
    - `_PYI_ARCHIVE_FILE`
    - `_PYI_PARENT_PROCESS_LEVEL`
    - `_PYI_APPLICATION_HOME_DIR`
    - `_PYI_SPLASH_IPC`
  - Tạo thư mục tạm thời dạng `_MEI%08x` trong `%TEMP%` (hàm `FUN_14000adf0`, `FUN_14000a600`).
  - Giải nén các DLL phụ thuộc, thiết lập `SetDllDirectoryW`.
  - Khởi tạo CPython runtime bằng các API: `PyInitConfig_Create`, `PyInitConfig_SetInt`, `PyInitConfig_SetStr`, `PyImport_ImportModule`.
  - Thiết lập biến `_MEIPASS` trỏ vào thư mục tạm và nạp `_pyinstaller_pyz` để thực thi script gốc.
- **REA Evidence:** `ev_1a70c19efa4ff76c42d352bc7b639610809d02bdd0cf128dc843d6e6bd0f118b` (`FUN_140004c60`), `ev_2848a0bb21f0c4af9e65d99fc9fff2ece9eb551b38ea9b7a873d5113646929b0` (`FUN_1400018f0`).

### Luồng 3: Khởi động Ứng dụng Python (`run.pyw` & `pet.app`)
- **Khởi tạo môi trường (`run.pyw`):**
  - Xác định đường dẫn thư mục ứng dụng tại `%APPDATA%\Mochi`.
  - Tự động tạo thư mục nếu chưa tồn tại (`Path.mkdir(parents=True, exist_ok=True)`).
  - Mở tệp nhật ký `pet.log` ở chế độ append (`a`, utf-8) và điều hướng `stdout`, `stderr` vào tệp log này.
  - Gọi hàm thực thi `pet.app.main()`.
- **Khởi tạo giao diện và tài nguyên (`pet.app`):**
  - Kiểm tra đơn phiên (Single Instance): Sử dụng định danh cửa sổ hoặc mutex `DesktopPetMochi`, nếu phát hiện tiến trình cũ đang chạy sẽ thông báo *"Mochi is already running"* và dừng lại.
  - Nạp tệp cấu hình `%APPDATA%\Mochi\config.json` qua `load_config()`.
  - Khởi tạo đối tượng ứng dụng Qt: `QGuiApplication`, thiết lập các thuộc tính cửa sổ không viền, nền trong suốt (`WA_TranslucentBackground`, `WA_ShowWithoutActivating`).
  - Khởi tạo biểu tượng khay hệ thống (`QSystemTrayIcon`) với các menu:
    - `breed_menu`: Chọn giống mèo.
    - `size_menu`: Chọn kích thước hiển thị.
    - `rem_menu`: Tùy chỉnh nhắc nhở.
    - `mood_menu`: Trạng thái cảm xúc của mèo.
    - `about_menu`: Thông tin phiên bản và liên kết trang chủ (`https://www.fortysevenlab.com`).

### Luồng 4: Vòng lặp Trọng tâm (Physics, State Machine, Senses)
- **Hệ thống vật lý & Trạng thái (`pet.cat`):**
  - Tọa độ mèo tính theo Qt logical pixels tại điểm tiếp xúc `(x, y)` (chân khi đứng, móng khi bám tường, lưng gáy khi bị nhấc).
  - Mô phỏng trọng lực, gia tốc bề mặt, lực ma sát, quán tính khi trượt khỏi mép, quỹ đạo nhảy đạn đạo (ballistic jumps).
  - Bề mặt tiếp xúc bao gồm: Thanh tác vụ Windows (Taskbar - `Shell_TrayWnd`), cửa sổ ứng dụng đang hoạt động (nhận diện qua HWND), hoặc icon desktop (ID âm).
- **Vẽ hình Procedural (`pet.art`):**
  - Vẽ trực tiếp bằng `QPainterPath`, `QPainter` trong khung chuẩn 100x100 đơn vị (không dùng file ảnh PNG/JPG ngoài).
  - Hỗ trợ các giống mèo khác nhau: thay đổi màu lông, độ xù (`fluff`), hình dáng tai, màu mắt, vết đốm.
- **Hệ thống giác quan (`pet.sense` & `pet.winscan`):**
  - `pet.winscan`: Dùng `ctypes` gọi `user32.dll` và `dwmapi.dll` để quét danh sách cửa sổ (bỏ qua `Shell_TrayWnd`, `PopupHost`, `Program Manager`), lấy tọa độ cửa sổ để mèo leo trèo.
  - `pet.uia`: Dùng giao diện COM UI Automation trong một luồng riêng để tìm các phần tử cụ thể bên trong ứng dụng (thanh công cụ, ô chat) mà mèo có thể đứng lên.
  - `pet.sense`:
    - Lấy thông tin pin (`GetSystemPowerStatus`).
    - Lấy mức tải CPU (`GetSystemTimes`).
    - Lấy thời gian người dùng không thao tác (`GetLastInputInfo`).
    - Lấy phiên nghe nhạc qua WinRT `GlobalSystemMediaTransportControlsSessionManager`.

---

## 6. THAO TÁC HỆ THỐNG VÀ ĐÁNH GIÁ AN TOÀN

### 6.1. Thao tác Tệp (File Operations)
1. **Thư mục tạm thời `%TEMP%`:**
   - Hành vi của PyInstaller Bootloader: Trích xuất các tệp thư viện và runtime vào `%TEMP%\_MEIxxxxxx` khi khởi động và dọn dẹp khi kết thúc.
2. **Thư mục dữ liệu người dùng `%APPDATA%\Mochi`:**
   - `pet.log`: Tệp ghi nhật ký hoạt động của ứng dụng.
   - `config.json`: Lưu trữ thiết lập người dùng (giống mèo, âm thanh, kích thước, token Telegram, cấu hình giờ cầu nguyện).
   - `mood.json` (trong `pet.mood`): Lưu trữ trạng thái cảm xúc, độ đói, năng lượng, vị trí ưa thích của mèo giữa các phiên làm việc.
3. **Kéo thả tệp (Drag-and-drop):**
   - Ứng dụng tiếp nhận sự kiện kéo tệp vào cửa sổ mèo (`toLocalFile`, `is_file`). Người dùng kéo tệp vào mèo để kích hoạt tính năng chuyển tiếp tệp (nếu cấu hình Telegram).

### 6.2. Thao tác Registry (Registry Operations)
1. **Khởi động cùng Windows (Autostart):**
   - Khóa: `HKEY_CURRENT_USER\Software\Microsoft\Windows\CurrentVersion\Run`
   - Giá trị: Tên `Mochi`, giá trị trỏ đến đường dẫn của `Mochi.exe`.
   - Hành vi: Ghi giá trị khi người dùng bật "Start with Windows" trong menu cấu hình; xóa giá trị khi người dùng tắt tính năng này.
2. **Phát hiện Trạng thái Camera / Microphone (`pet.sense`):**
   - Khóa: `HKEY_CURRENT_USER\Software\Microsoft\Windows\CurrentVersion\CapabilityAccessManager\ConsentStore\webcam` và `...\microphone`.
   - Hành vi: Đọc trạng thái truy cập thiết bị (read-only) để biết người dùng có đang họp hoặc dùng mic/cam hay không nhằm điều chỉnh hành vi của mèo (ví dụ: giữ yên lặng, không làm phiền).

### 6.3. Thao tác Mạng (Network Operations)
Phân tích tĩnh phát hiện 3 kết nối mạng có bằng chứng chuỗi và mã rõ ràng:
1. **Inbound - Local HTTP Webhook Server (`pet.notify`):**
   - Địa chỉ lắng nghe: `http://127.0.0.1:47647/event`
   - Giao thức: HTTP POST cục bộ (sử dụng `http.server.ThreadingHTTPServer`).
   - Ràng buộc: Ràng buộc chặt chẽ vào giao diện loopback `127.0.0.1`. **Không mở ra mạng ngoài LAN/Internet**.
   - Mục đích: Nhận payload JSON `{type, title, text}` từ các script cục bộ hoặc công cụ lập trình (ví dụ: Claude Code hooks) để hiển thị thông báo.
2. **Outbound - Telegram Bot API (`pet.telegram`):**
   - URL: `https://api.telegram.org/bot<token>/sendDocument`
   - Thư viện: `urllib.request.urlopen`.
   - Ràng buộc: **Mặc định tắt hoàn toàn**. Chỉ kích hoạt khi người dùng chủ động cấu hình `telegram_bot_token` và `telegram_chat_id` trong `config.json` hoặc biến môi trường `MOCHI_TELEGRAM_TOKEN`.
   - Mục đích: Gửi tệp được kéo thả vào cửa sổ chú mèo đến chat Telegram của chính người dùng.
3. **Outbound - Lấy giờ cầu nguyện (`pet.sense`):**
   - URL: `https://api.aladhan.com/v1/timingsByCity?...`
   - Ràng buộc: Chỉ gọi khi người dùng bật tính năng `prayer` và cấu hình thành phố (`prayer_city`, `prayer_country`).
4. **Outbound - Trang web tác giả (`pet.app`):**
   - URL: `https://www.fortysevenlab.com` (chỉ mở qua trình duyệt mặc định khi bấm menu "About").

### 6.4. Đánh giá An ninh & Điểm Đáng chú ý
- **Không có hành vi độc hại:** Không phát hiện mã độc, phần mềm gián điệp, keylogger hay hành vi kết nối C2 ngầm.
- **Quyền riêng tư:** Thao tác đọc registry kiểm tra camera/mic là thao tác đọc trạng thái của hệ thống Windows (Windows Capability Access Manager), không chứa mã chụp ảnh màn hình lén hay ghi âm lén.
- **Tính an toàn của cổng cục bộ:** Cổng `47647` chỉ lắng nghe trên `127.0.0.1`, không thể truy cập từ máy khác trong mạng.
- **Bảo mật mã nguồn:** Tệp sử dụng PyInstaller chuẩn. Bytecode CPython 3.14 không bị mã hóa hay xáo trộn phức tạp (unobfuscated standard marshal), các tên biến, tên hàm và docstring còn nguyên vẹn trong kho lưu trữ PYZ.

---

## 7. CÁC HẰNG SỐ, CỜ VÀ ĐIỀU KIỆN CHI PHỐI HÀNH VI

| Thành phần | Hằng số / Biến cờ | Ý nghĩa được xác nhận | Nơi lưu trữ / Cơ chế |
|---|---|---|---|
| **Mạng cục bộ** | `PORT = 47647`, IP `127.0.0.1` | Cổng HTTP Server nhận event nội bộ | `pet.notify` |
| **Telegram API** | `telegram_bot_token`, `telegram_chat_id` | Thông tin xác thực bot Telegram | `config.json` hoặc env `MOCHI_TELEGRAM_TOKEN` |
| **Khởi động** | `autostart` (bool) | Bật/tắt chạy cùng Windows | `config.json` & Registry `HKCU\...\Run` |
| **Giống mèo** | `breed` (chuỗi tên giống) | Xác định bảng màu và hình dạng mèo | `config.json` & `pet.art` |
| **Kích thước** | `scale` (float / int) | Tỉ lệ phóng to/thu nhỏ của mèo | `config.json` & `pet.app` |
| **Nhắc nhở** | `eyes_min`, `stretch_min`, `water_min` | Chu kỳ phút giữa các lần nhắc nghỉ | `pet.routines` & `config.json` |
| **Pomodoro** | `focus_len`, `break_len` | Thời gian tập trung và nghỉ ngơi | `pet.routines` |
| **Giờ cầu nguyện**| `prayer` (bool), `prayer_city`, `prayer_country` | Bật/tắt đồng bộ giờ cầu nguyện | `config.json` & `pet.sense` |
| **Đơn phiên** | `DesktopPetMochi` | Khóa nhận diện ứng dụng đang chạy | `pet.app` |

---

## 8. PHÂN TÁCH MỨC ĐỘ BẰNG CHỨNG (OBSERVED / INFERRED / UNKNOWN)

### 8.1. Quan sát trực tiếp (Directly Observed)
- Tệp là PE32+ x86_64 chứa PyInstaller Onefile Bootloader biên dịch bằng MSVC.
- Sử dụng runtime CPython phiên bản 3.14 (`python314.dll`), thư viện `PySide6` (Qt 6.x) và `winrt`.
- Cấu trúc tệp gồm 352 KB phần đầu PE và 63.4 MB overlay chứa 274 thành phần trong PKG TOC và 748 thành phần trong `PYZ.pyz`.
- Không có chữ ký số Authenticode.
- Gói ứng dụng mang tên `pet` với 13 module cụ thể, phục vụ việc hiển thị chú mèo máy tính và các nhắc nhở công việc.
- Cổng HTTP nội bộ được cố định tại `127.0.0.1:47647`.

### 8.2. Suy luận có cơ sở (Well-Supported Inferences)
- PyInstaller sử dụng CPython 3.14 (phiên bản mới nhất hoặc preview build), do đó việc phân tích bytecode bằng các công cụ dịch ngược Python cũ (dưới 3.13) sẽ không đọc trực tiếp được toàn bộ opcode mà cần công cụ hỗ trợ chuẩn marshal 3.14.
- Ứng dụng được thiết kế cho người làm việc văn phòng / lập trình viên (có tính năng Pomodoro, nhắc nghỉ mắt theo quy tắc công thái học 20-20-20, và webhook nhận sự kiện từ Claude Code / test runner).

### 8.3. Điều chưa xác định (Unknowns / Limitations)
- Không có mã nguồn C++ gốc của bootloader (Ghidra chỉ cung cấp pseudocode dịch ngược từ mã máy).
- Mã nguồn Python gốc `.py` (comments ban đầu của tác giả) đã được biên dịch thành bytecode `.pyc`, tuy nhiên tên hàm, docstring và cấu trúc lớp được bảo toàn đầy đủ trong PYZ.

---

## 9. CHUẨN BỊ CHO CÁC HƯỚNG THAY ĐỔI / TÙY BIẾN SAU NÀY

Dưới đây là bản đồ định hướng nếu bạn muốn can thiệp hoặc thay đổi hành vi của ứng dụng:

### 9.1. Các loại thay đổi thường gặp và vị trí tương ứng

1. **Thay đổi Ngoại hình, Màu sắc hoặc Thêm Giống Mèo Mới:**
   - **Vị trí:** Module `pet.art`
   - **Cơ chế:** Sửa đổi định nghĩa dataclass `Breed` (màu lông `light`, `shade`, `line`, màu mắt `iris`, tai, mũi `nose`, độ xù `fluff`). Do mèo được vẽ hoàn toàn bằng toán học qua `QPainter`, chỉ cần điều chỉnh các tham số màu sắc và tỷ lệ tọa độ.

2. **Thay đổi Vật lý, Tốc độ Di chuyển, Tương tác Taskbar & Cửa sổ:**
   - **Vị trí:** Module `pet.cat` và `pet.winscan`
   - **Cơ chế:** Điều chỉnh các biến gia tốc trọng lực, tốc độ chạy, độ nảy khi tiếp đất, khoảng cách nhận diện bề mặt thanh taskbar (`Shell_TrayWnd`) hoặc điều kiện leo trèo viền cửa sổ.

3. **Thay đổi / Tắt các Nhắc nhở (Pomodoro, Nghỉ mắt, Uống nước):**
   - **Vị trí:** Module `pet.routines`
   - **Cơ chế:** Điều chỉnh các hằng số chu kỳ thời gian mặc định (`eyes_min`, `stretch_min`, `water_min`) hoặc nội dung chuỗi hiển thị trong bong bóng thoại.

4. **Tùy biến Cổng Webhook hoặc Thêm Endpoint Nhận Thông Báo:**
   - **Vị trí:** Module `pet.notify`
   - **Cơ chế:** Thay đổi cổng `47647` hoặc bổ sung các kiểu sự kiện mới (`type`) ngoài các loại mặc định (`mail`, `claude_done`, `claude_attention`, `tests_failed`, `tests_passed`, `note`).

5. **Thay đổi Tích hợp Telegram hoặc Chuyển tiếp Dữ liệu:**
   - **Vị trí:** Module `pet.telegram`
   - **Cơ chế:** Thay đổi logic tải tệp hoặc tích hợp sang nền tảng khác (Discord webhook, Slack, v.v.).

### 9.2. Thông tin cần xác định trước khi thực hiện một thay đổi cụ thể
Khi bạn sẵn sàng mô tả hành vi muốn thay đổi, chúng ta sẽ cần thống nhất:
1. **Phạm vi thay đổi:** Bạn muốn thay đổi về giao diện hiển thị (hình vẽ mèo), logic hành vi (vật lý, nhắc nhở), hay tích hợp hệ thống (mạng, phím tắt, khay hệ thống)?
2. **Phương pháp can thiệp:**
   - *Hướng A (Trích xuất và chạy bằng Python trực tiếp):* Trích xuất các module `pet/` từ tệp nén PYZ ra thư mục mã nguồn Python sạch, chỉnh sửa trực tiếp trên file `.py` và chạy/đóng gói lại. Đây là hướng sạch sẽ và an toàn nhất đối với ứng dụng Python/PyInstaller.
   - *Hướng B (Vá nhị phân / Patching):* Sửa đổi trực tiếp trong kho lưu trữ nhị phân của `Mochi.exe` (chỉ phù hợp với thay đổi nhỏ như chuỗi, số cổng, URL).

---
*Báo cáo được hoàn thành tự động bằng REA Static Analysis Engine. Chưa có bất kỳ hành động sửa đổi hay tạo tệp EXE mới nào được thực hiện.*

