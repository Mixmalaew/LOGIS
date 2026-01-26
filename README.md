# 📦 ระบบติดตามพัสดุแบบเรียลไทม์ (Real-time Package Tracking System)

## วัตถุประสงค์
ระบบนี้เป็นการสาธิต (Proof of Concept) สำหรับการเชื่อมต่อ Excel กับเว็บไซต์ HTML เพื่อแสดงข้อมูลการติดตามพัสดุแบบเรียลไทม์บนแผนที่ Interactive

## 📁 ไฟล์ที่มีในโปรเจค

### 1. **tracking_system.xlsx** (ไฟล์ Excel หลัก)
   - **Sheet "ข้อมูลพัสดุ"**: ข้อมูล 15 รายการพัสดุ
     - Tracking Number: เลขติดตามพัสดุ
     - ผู้ส่ง, ผู้รับ: ข้อมูลส่วนบุคคล
     - สถานะปัจจุบัน: กำลังขนส่ง / ถึงแล้ว / รออนุมัติผู้รับ
     - Latitude, Longitude: ตำแหน่งปัจจุบัน
     - Timestamp: เวลาล่าสุด
     - ความเร็ว (km/h): ความเร็วเฉลี่ย
     - ระยะทางเหลือ (km): ระยะที่เหลือ
     - **ระยะทางจริง (km)**: คำนวณด้วยสูตร Haversine ✨

   - **Sheet "Dashboard"**: สรุปสถิติ
     - จำนวนพัสดุทั้งหมด
     - จำนวนตามสถานะต่างๆ

   - **Sheet "สูตร & หมายเหตุ"**: อธิบายการคำนวณ

### 2. **tracking_data.csv** (ข้อมูล CSV)
   - ไฟล์ CSV ใช้สำหรับอ่านข้อมูลจาก JavaScript
   - ต้องอัปเดตด้วยตนเองเมื่อเปลี่ยนข้อมูลใน Excel
   - **คำแนะนำ**: Copy จาก Sheet "ข้อมูลพัสดุ" ใน Excel แล้ว Save As เป็น CSV

### 3. **index.html** (เว็บไซต์)
   - หน้าแรก (Home): บทนำและข้อมูลทั่วไป
   - ทฤษฎี (Theory): อธิบายแนวคิด AI/Big Data
   - นวัตกรรม (Innovations): เทคโนโลยีล่าสุด
   - กรณีศึกษา (Cases): ตัวอย่างจริง
   - ทดลอง AI (Simulation): ทดสอบการคำนวณ
   - **📦 ติดตามพัสดุ (Tracking)**: หน้าแสดงแผนที่และสถิติ ✨
   - อ้างอิง (References): แหล่งข้อมูล

### 4. **REPORT.txt** (รายงาน)
   - คำอธิบายรายละเอียดทั้งหมด
   - สูตรการคำนวณ
   - ข้อจำกัด
   - ทางเลือกพัฒนา

## 🚀 วิธีการใช้งาน

### ขั้นที่ 1: ดูเว็บไซต์
1. เปิด **index.html** ในเบราว์เซอร์ของคุณ
2. คลิกที่ "📦 ติดตามพัสดุ" ในเมนู

### ขั้นที่ 2: ดูแผนที่
- **แผนที่ Interactive**: แสดงตำแหน่งพัสดุทั้งหมด
  - 🔴 สีแดง = กำลังขนส่ง
  - 🟢 สีเขียว = ถึงแล้ว
  - 🟠 สีส้ม = รออนุมัติผู้รับ
- **คลิกจุด** เพื่อดูรายละเอียดพัสดุ

### ขั้นที่ 3: ดูสถิติ
- **Dashboard**: แสดงจำนวนพัสดุตามสถานะ
- **ตาราง**: รายละเอียดพัสดุทั้งหมด

### ขั้นที่ 4: อัปเดตข้อมูล (ถ้าต้องการ)
1. แก้ไข **tracking_system.xlsx**
2. Copy ข้อมูลใหม่
3. Save เป็น **tracking_data.csv**
4. Refresh หน้าเว็บ (F5)

## 🔄 Auto-Refresh Feature
เว็บจะ **auto-refresh ข้อมูล** ทุก 30 วินาทีโดยอัตโนมัติ เมื่อค่าเปลี่ยนแปลง แผนที่จะอัปเดตทันที

## 🗺️ เทคโนโลยีที่ใช้

| เทคโนโลยี | วัตถุประสงค์ |
|-----------|-----------|
| **Excel** | สร้างและจัดเก็บข้อมูล |
| **CSV** | ระเหว่างข้อมูล Excel กับ Web |
| **HTML5** | โครงสร้างหน้าเว็บ |
| **CSS3** | ออกแบบและสไตล์ |
| **JavaScript** | โลจิกและ Interactivity |
| **Leaflet.js** | แผนที่ Interactive (OpenStreetMap) |
| **OpenStreetMap** | ข้อมูลแผนที่ (ฟรี) |

## 📊 สูตรการคำนวณ

### สูตร Haversine (คำนวณระยะทาง)
```
d = 2R * arcsin(√(sin²((lat2-lat1)/2) + cos(lat1) × cos(lat2) × sin²((lon2-lon1)/2)))
```

### ในรูป Excel:
```excel
=6371 * 2 * ASIN(SQRT(
  SIN(RADIANS($G2-$E2)/2)^2 + 
  COS(RADIANS($E2)) * COS(RADIANS($G2)) * 
  SIN(RADIANS($H2-$F2)/2)^2
))
```

โดยที่:
- E = Latitude ปัจจุบัน
- F = Longitude ปัจจุบัน
- G = Latitude ปลายทาง
- H = Longitude ปลายทาง
- ผลลัพธ์ = ระยะทาง (km)

## ⚠️ ข้อจำกัด

1. **ไม่มี Real-time ที่แท้จริง**: ต้องอัปเดต CSV ด้วยตนเอง
2. **ไม่มี Backend**: ไม่มีฐานข้อมูล
3. **ไม่มี GPS Integration**: ต้องใส่ข้อมูล Lat/Lon ด้วยตนเอง
4. **Single-user**: ไม่รองรับหลาย users พร้อมกัน
5. **ไม่มี Authentication**: ไม่มีระบบรักษาความปลอดภัย

## 💡 ข้อเสนอแนะสำหรับการพัฒนา

### การปรับปรุง ระยะสั้น (1-2 สัปดาห์)
- [ ] Slicer Filter ใน Excel Dashboard
- [ ] Export Report ได้จากเว็บ
- [ ] Dark Mode สำหรับหน้า Tracking
- [ ] Mobile Responsive ที่ดีขึ้น

### การพัฒนา ระยะกลาง (1-2 เดือน)
- [ ] Backend Server (Node.js / Python)
- [ ] Database (PostgreSQL / MongoDB)
- [ ] Real-time Data Sync (WebSocket / Firebase)
- [ ] Mobile App (React Native / Flutter)

### ระบบเต็ม ระยะยาว (3-6 เดือน)
- [ ] Cloud Deployment (AWS / Google Cloud / Azure)
- [ ] GPS Integration ที่แท้จริง
- [ ] Route Optimization Algorithm
- [ ] Analytics Dashboard
- [ ] Notification System
- [ ] Payment Integration

## 📞 ติดต่อ

**จัดทำโดย**: นายกฤษกร เวชกุล  
**รหัสนักศึกษา**: 6611011940014  
**สาขา**: การจัดการโลจิสติกส์  
**มหาวิทยาลัย**: เทคโนโลยีพระจอมเกล้าพระนครเหนือ  
**Email**: mixgamethai2548@gmail.com

## 📄 ลิขสิทธิ์

© 2026 All Rights Reserved | Made with ❤️ and AI

---

**บันทึก**: โปรเจคนี้เป็นการศึกษาและสาธิตเท่านั้น สำหรับใช้ในการเรียนการสอน
