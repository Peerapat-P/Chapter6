ชื่อ-นามสกุล และ รหัสนักศึกษา : นายพีรพัฒน์ พร้อมพงษา 6714952009

ชื่อโมเดล AI ที่ใช้ deformable DETR ที่มา https://huggingface.co/SenseTime/deformable-detr

รายละเอียดการทำงานของแอปพลิเคชัน แอปนี้เป็นโปรแกรมตรวจจับและนับจำนวนรถยนต์ในภาพ โดยใช้โมเดล Deformable DETR (SenseTime/deformable-detr) ซึ่งเทรนมากับชุดข้อมูล COCO ผ่านไลบรารี Hugging Face Transformers และใช้ OpenCV จัดการภาพ
ขั้นตอนการทำงาน:
โหลดโมเดล: โหลด image processor และโมเดล Deformable DETR (ครั้งแรกจะดาวน์โหลดอัตโนมัติ)
อ่านภาพ: อ่านไฟล์ test.jpg ด้วย OpenCV แล้วแปลงสีจาก BGR เป็น RGB
เตรียมภาพ: processor ปรับขนาดและ normalize ภาพให้เป็น tensor
ตรวจจับวัตถุ: ส่งภาพเข้าโมเดล ซึ่ง ResNet-50 สกัด feature หลายขนาด จากนั้น Encoder และ Decoder ที่ใช้ Deformable Attention จะทำนายคลาสและตำแหน่งกรอบของวัตถุ
กรองผลลัพธ์: ตัดผลที่ความมั่นใจต่ำกว่า 0.5 แล้วเก็บไว้เฉพาะคลาส car
แสดงผล: วาดกรอบและคะแนนบนรถแต่ละคัน แสดงจำนวนรถที่มุมภาพ พิมพ์ผลใน terminal บันทึกเป็น result.jpg และเปิดหน้าต่างแสดงภาพ

วิธีติดตั้งและการรันโปรแกรม ต้องมี Python 3.10 ขึ้นไป รันคำสั่งต่อไปนี้ใน PowerShell ที่โฟลเดอร์ของโปรเจกต์
powershell
# 1. สร้าง virtual environment
py -m venv venv

# 2. เปิดใช้งาน venv
.\venv\Scripts\Activate.ps1

# 3. ติดตั้งไลบรารี
pip install -r requirements.txt

# 4. รันโปรแกรม (ต้องมีไฟล์ test.jpg อยู่ในโฟลเดอร์เดียวกับ app.py)
python app.py

เนื้อหาไฟล์ requirements.txt:
opencv-python
torch
transformers
timm

รูปภาพผลการทำงาน
<img width="612" height="408" alt="result" src="https://github.com/user-attachments/assets/7123dafd-6e49-4ca4-9cad-c5441a74ae28" />
