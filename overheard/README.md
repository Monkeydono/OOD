# Overheard

เว็บบอร์ดสำหรับโพสต์คำพูดแปลก ๆ หรือตลก ๆ ที่ได้ยินแถวมหาลัย
โพสต์ได้ ติดสถานที่ที่ได้ยิน กรองตามสถานที่ และกดโหวตอันที่ชอบ

ทำด้วย Django เพื่อสาธิตสามเรื่อง: ฟังก์ชันของเว็บแอป, รูปแบบ MVT, และ migration


## วิธีรัน

```
python -m venv .venv
.venv\Scripts\activate        (Windows cmd)
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

เปิด http://127.0.0.1:8000/
หน้าจัดการข้อมูล (ต้องสร้าง user ก่อนด้วย `python manage.py createsuperuser`) อยู่ที่ /admin/
รันเทสต์: `python manage.py test`


## โครงสร้าง

```
overheard/
  manage.py            คำสั่งจัดการโปรเจกต์
  core/                ตั้งค่าโปรเจกต์
    settings.py        ค่าตั้งต่าง ๆ (ฐานข้อมูล แอป ภาษา)
    urls.py            เส้นทาง URL หลัก
  quotes/              แอปหลัก
    models.py          โครงสร้างข้อมูล (ตาราง Quote)
    views.py           ตัวรับ request แล้วส่งข้อมูลไปหน้าเว็บ
    urls.py            ผูก URL เข้ากับ view
    forms.py           ฟอร์มที่สร้างจาก model
    templates/quotes/  ไฟล์ HTML
    migrations/        ประวัติการเปลี่ยนโครงสร้างตาราง
```


## Web service (API) กับ Postman

โจทย์ให้โชว์สองอย่าง web app กับ web service
- web app     = หน้าเว็บ HTML สำหรับคนดู เปิดในเบราว์เซอร์
- web service = ส่งข้อมูลดิบเป็น JSON ให้โปรแกรมอื่นเรียกใช้ ไม่มีหน้าตา

โปรเจกต์นี้มี API หนึ่งเส้นที่ /api/quotes/
- GET  /api/quotes/   คืนคำพูดทั้งหมดเป็น JSON
- POST /api/quotes/   สร้างคำพูดใหม่จากข้อมูล JSON ที่ส่งเข้าไป

Postman คือโปรแกรมไว้ยิงทดสอบ API แล้วดูผล JSON โดยไม่ต้องเขียนโค้ด

เดโมใน Postman แบบดึงข้อมูล
1. เลือก method GET
2. ใส่ URL  http://127.0.0.1:8000/api/quotes/
3. กด Send จะเห็น JSON รายการคำพูดกลับมา

เดโมใน Postman แบบสร้างใหม่
1. เลือก method POST
2. ใส่ URL เดิม
3. ไปแท็บ Body เลือก raw แล้วเปลี่ยนชนิดเป็น JSON
4. ใส่ข้อมูล
       {
         "text": "อะไรก็ได้ที่ได้ยินมา",
         "location": "Canteen",
         "submitted_by": "nan"
       }
5. กด Send จะได้ JSON ของคำพูดที่เพิ่งสร้าง กลับไปรีเฟรชหน้าเว็บจะเห็นโผล่ด้วย

ประเด็นที่พูดได้ดี ข้อมูลชุดเดียวกันเข้าถึงได้สองทาง คนเข้าผ่านหน้าเว็บ ส่วนโปรแกรมอื่นเข้าผ่าน API


## MVT คืออะไร

Django แบ่งงานเป็นสามส่วน คล้าย MVC แต่เรียกชื่อต่างกัน

- Model  = ข้อมูล  ->  models.py  (คลาส Quote หนึ่งคลาสเท่ากับตารางหนึ่งตาราง)
- View   = ตรรกะ   ->  views.py   (รับ request ดึงข้อมูลจาก model แล้วเลือก template)
- Template = หน้าตา -> templates/  (HTML ล้วน ไม่มีตรรกะปนอยู่)

เส้นทางเวลามีคนเปิดหน้าแรกหนึ่งครั้ง:
เบราว์เซอร์ขอ "/"  ->  core/urls.py ส่งต่อให้ quotes/urls.py  ->  เรียก view quote_list
->  view ถาม model ว่ามี Quote อะไรบ้าง  ->  ส่งข้อมูลให้ quote_list.html วาดหน้าเว็บกลับไป


## Migration คืออะไร

ตอนแก้ model (เพิ่ม/ลบ field) เราไม่ได้ไปแก้ตารางในฐานข้อมูลเอง
Django จดการเปลี่ยนแปลงไว้เป็นไฟล์ใน migrations/ แล้วเอาไปแก้ตารางให้

สองคำสั่งที่ต้องรู้
- makemigrations : ดูว่า model เปลี่ยนไปจากเดิมยังไง แล้วเขียนไฟล์ migration ให้
- migrate        : เอาไฟล์ migration ไปแก้โครงสร้างตารางจริง

โปรเจกต์นี้มีสองไฟล์เป็นเรื่องเล่า
- 0001_initial.py       สร้างตาราง Quote ครั้งแรก (ตอนนั้นยังไม่มีปุ่มโหวต)
- 0002_quote_upvotes.py ต่อมาอยากให้โหวตได้ เลยเพิ่มคอลัมน์ upvotes โดยไม่ต้องลบตารางทิ้ง


## สาธิต migration สด ๆ (แนะนำให้ซ้อมก่อน)

โชว์ว่าแก้ model แล้ว migration เกิดขึ้นเองได้

1. เปิด quotes/models.py เพิ่มบรรทัดนี้เข้าไปในคลาส Quote
       mood = models.CharField(max_length=20, default="neutral")
2. รัน  python manage.py makemigrations
       Django สร้างไฟล์ใหม่ 0003_quote_mood.py ให้เห็น
3. รัน  python manage.py migrate
       คอลัมน์ mood ถูกเพิ่มเข้าตารางจริง ข้อมูลเดิมไม่หาย เว็บยังรันได้


## แผนพูด 10 นาที

1. เปิดเว็บ เดโมฟังก์ชัน web app (1.5 นาที)
   โพสต์คำพูดใหม่ กดโหวต กดกรองตามสถานที่

2. เดโม web service ด้วย Postman (1.5 นาที)
   ยิง GET /api/quotes/ ให้เห็น JSON แล้วยิง POST สร้างใหม่ กลับไปรีเฟรชหน้าเว็บให้เห็นว่าโผล่

3. อธิบาย MVT เปิดโค้ดประกอบ (3.5 นาที)
   ชี้ models.py คือ Model, views.py คือ View, ไฟล์ใน templates คือ Template
   ลากเส้นการทำงานหนึ่งรอบตามหัวข้อ MVT ด้านบน

4. อธิบาย migration (2.5 นาที)
   เปิดไฟล์ 0001 กับ 0002 เล่าเป็นเรื่อง แล้วสาธิตเพิ่ม field สดตามหัวข้อด้านบน

5. สรุป (1 นาที)
   ข้อมูลอยู่ที่ Model ตรรกะอยู่ที่ View หน้าตาอยู่ที่ Template
   migration ทำให้แก้ฐานข้อมูลได้โดยไม่ทำข้อมูลเดิมพัง


## คำถามที่อาจโดนถาม

- ทำไมเรียก MVT ไม่ใช่ MVC : แนวคิดเดียวกัน แต่ Django เรียก controller ว่า view และเรียกส่วน HTML ว่า template
- F() ในฟังก์ชันโหวตคืออะไร : สั่งให้ฐานข้อมูลบวกเลขเองแบบปลอดภัย กันกรณีหลายคนกดพร้อมกัน
- ทำไมต้องมี migration : ถ้าตารางถูกใช้งานอยู่แล้ว การค่อย ๆ อัปเดตโครงสร้างทีละสเต็ปทำให้ข้อมูลเดิมไม่หาย
