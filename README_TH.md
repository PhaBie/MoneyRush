# MONEY RUSH — The Rich Collector

เกมเก็บเหรียญด้วย Python + Pygame Zero ใช้ตัวละครเศรษฐีหุ่นยนต์จากภาพที่ผู้ใช้ส่งมา

## 1) ติดตั้งโปรแกรม
1. ติดตั้ง Python 3.10 หรือใหม่กว่า จาก https://www.python.org/downloads/
2. ตอนติดตั้ง Python ให้ติ๊ก **Add Python to PATH**
3. เปิด Command Prompt ในโฟลเดอร์ MoneyRush แล้วรัน:

```bash
python -m pip install -r requirements.txt
```

หากต้องการติดตั้งเฉพาะตัวเล่นเกม ใช้ `python -m pip install pgzero`

## 2) วิธีเล่น
- ดับเบิลคลิก `run_game.bat` หรือเปิด Command Prompt แล้วรัน `python main.py` (หรือ `python -m pgzero main.py`)
- กด SPACE เพื่อเริ่มเกม
- ใช้ลูกศรซ้าย/ขวา หรือ A/D เพื่อเคลื่อนที่
- เก็บเหรียญทองเพื่อเพิ่มคะแนน
- ถ้าเหรียญตกถึงพื้นจะเสีย 1 ชีวิต
- เมื่อจบเกมกด SPACE เพื่อเริ่มใหม่
- กด ESC ระหว่างเล่นเพื่อกลับหน้าเมนู

## 3) โครงสร้างไฟล์
```text
MoneyRush/
├── main.py
├── requirements.txt
├── run_game.bat
├── build_windows.bat
├── images/
│   ├── moneybot.png
│   └── coin.png
└── sounds/
    ├── getcoin.wav
    ├── misscoin.wav
    └── gameover.wav
```

## 4) วิธี Build เป็นไฟล์ EXE (Windows)
1. เปิดโฟลเดอร์โปรเจกต์
2. ดับเบิลคลิก `build_windows.bat`
3. รอจนติดตั้งไลบรารีและ PyInstaller ทำงานเสร็จ
4. ไฟล์เกมอยู่ที่ `dist\MoneyRush\MoneyRush.exe`
5. คัดลอกทั้งโฟลเดอร์ `dist\MoneyRush` ไปเครื่องอื่น (อย่าคัดลอกเฉพาะ EXE เพราะมีไฟล์ประกอบ)

หมายเหตุ: การ Build EXE ควรทำบน Windows เพื่อให้ได้ไฟล์ EXE สำหรับ Windows โดยตรง ต้องเชื่อมต่ออินเทอร์เน็ตในขั้นติดตั้งแพ็กเกจครั้งแรก

## 5) แก้ปัญหาเบื้องต้น
- `python is not recognized`: ติดตั้ง Python ใหม่และเลือก Add Python to PATH
- `No module named pgzrun`: รัน `python -m pip install pgzero`
- หน้าต่างเกมเปิดแล้วปิดทันที: เปิด Command Prompt ในโฟลเดอร์เกมแล้วรัน `python main.py` เพื่ออ่านข้อความ error
- ภาพไม่ขึ้น: ตรวจสอบว่าโฟลเดอร์ `images` อยู่ระดับเดียวกับ `main.py` และชื่อไฟล์เป็นตัวพิมพ์เล็กตามตัวอย่าง

## 6) จุดที่ใช้เรียนรู้จากเอกสาร Pygame Zero
- `Actor`: สร้างตัวละครและเหรียญ
- `keyboard`: อ่านปุ่มควบคุม
- `update(dt)`: อัปเดตการเคลื่อนที่ทุกเฟรม
- `draw()`: วาดฉากและ HUD
- `colliderect()`: ตรวจสอบการชนเพื่อเก็บเหรียญ
- `random`: สุ่มตำแหน่งเหรียญ
- `sounds`: เล่นเสียงประกอบ
