import cv2
import torch
from transformers import AutoImageProcessor, AutoModelForObjectDetection

# ---------- 1. โหลดโมเดล ----------
model_name = "SenseTime/deformable-detr"
processor = AutoImageProcessor.from_pretrained(model_name)
model = AutoModelForObjectDetection.from_pretrained(model_name)
model.eval()

# ---------- 2. อ่านรูป ----------
img = cv2.imread("test.jpg")
if img is None:
    raise FileNotFoundError("หาไฟล์ test.jpg ไม่เจอ ลองเช็กชื่อและตำแหน่งไฟล์")
rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

# ---------- 3. ให้โมเดลตรวจจับ ----------
inputs = processor(images=rgb, return_tensors="pt")
with torch.no_grad():
    outputs = model(**inputs)

h, w = rgb.shape[:2]
results = processor.post_process_object_detection(
    outputs, target_sizes=[(h, w)], threshold=0.5
)[0]

# ---------- 4. กรองเอาเฉพาะรถ แล้ววาดกรอบ ----------
TARGET_CLASSES = {"car"}   # คลาสที่ต้องการตรวจจับ

count = 0
for score, label, box in zip(results["scores"], results["labels"], results["boxes"]):
    name = model.config.id2label[label.item()]
    if name not in TARGET_CLASSES:
        continue   # ข้ามวัตถุที่ไม่ใช่รถ

    count += 1
    x1, y1, x2, y2 = map(int, box.tolist())
    print(f"{name}: {score:.2f} at {[x1, y1, x2, y2]}")
    cv2.rectangle(img, (x1, y1), (x2, y2), (0, 255, 0), 2)
    cv2.putText(img, f"{name} {score:.2f}", (x1, max(y1 - 5, 15)),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

print(f"พบรถทั้งหมด {count} คัน")
cv2.putText(img, f"Cars: {count}", (10, 30),
            cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

# ---------- 5. บันทึกและแสดงผล ----------
cv2.imwrite("result.jpg", img)
cv2.imshow("Deformable DETR - Car Detection", img)
cv2.waitKey(0)
cv2.destroyAllWindows()