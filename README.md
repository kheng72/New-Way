# QR Classroom Attendance System

ระบบจัดการการเช็คชื่อเข้าเรียนด้วย QR Code พัฒนาด้วย Django สำหรับ Smart Classroom

## คุณสมบัติเด่น (Features)
- **ระบบสมาชิก (Authentication):** รองรับทั้งอาจารย์และนักศึกษา
- **การจัดการรายวิชา (Course Management):** อาจารย์สามารถสร้างวิชาและกลุ่มเรียนได้
- **การสร้างเซสชันการสอน (Class Sessions):** กำหนดเวลาเริ่ม-จบ และสถานที่เรียน
- **ระบบ QR Code (Attendance via QR):** สร้าง QR Code แบบระบุตัวตนและจำกัดเวลา
- **แดชบอร์ดสรุปผล (Dashboards):** ดูสถิติการเข้าเรียนของนักศึกษา

## การติดตั้งและเริ่มใช้งาน (Setup Instructions)

### 1. ความต้องการเบื้องต้น (Prerequisites)
- Python 3.10 ขึ้นไป
- pip (Python Package Installer)

### 2. การติดตั้ง (Installation)
1. **Clone project และเข้าไปยังโฟลเดอร์:**
   ```bash
   cd qr_attendance
   ```

2. **สร้าง Virtual Environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # สำหรับ Linux/macOS
   # venv\Scripts\activate  # สำหรับ Windows
   ```

3. **ติดตั้งไลบรารีที่จำเป็น:**
   ```bash
   pip install -r requirements.txt
   ```

### 3. การเตรียมฐานข้อมูล (Database Setup)
1. **เรียกใช้การ Migrate เพื่อสร้างตาราง:**
   ```bash
   python manage.py migrate
   ```

2. **สร้างบัญชีผู้จัดการระบบ (Superuser):**
   ```bash
   python manage.py createsuperuser
   ```

3. **(ตัวเลือก) เตรียมข้อมูลเริ่มต้น (Test Data):**
   ```bash
   python setup_test_data.py
   ```

### 4. การรันเซิร์ฟเวอร์ (Running the Project)
เริ่มรันเซิร์ฟเวอร์ในเครื่องของคุณ:
```bash
python manage.py runserver
```
จากนั้นเปิดบราวเซอร์ไปที่ `http://127.0.0.1:8000`

---

## ข้อมูลเพิ่มเติมอื่นๆ
- ระบบใช้ **Bootstrap 5 (via CDN)** สำหรับการออกแบบ UI
- รูปภาพโปรไฟล์จะถูกเก็บไว้ในโฟลเดอร์ `media/`
- ข้อมูลฐานข้อมูลเริ่มต้นเก็บไว้ใน `db.sqlite3`
