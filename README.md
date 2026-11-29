# OpenBot Agent Skills

ชุดส่งต่อสกิลที่ติดตั้งในเวิร์กสเปซทีม 20 บทบาท ดูรายชื่อสกิลตามบทบาทและรุ่นที่ตรงกับแต่ละบทบาทได้ใน [manifest.json](manifest.json)

## ขั้นตอนตัดคลิปสั้น

1. **ล็อกบรีฟและบท** ระบุคนดู เป้าหมาย ความยาว ฮุค และสิ่งที่อยากให้คนดูทำต่อ ตรวจบทและที่มาของข้อมูลก่อนอัดเสียง
2. **ตัดภาพร่าง** เรียงเสียงพูด ตัดช่วงเงียบและเทกซ้ำ แล้ววางภาพหลักกับภาพประกอบตามคำพูด ตรวจจังหวะและเฟรมเปิดก่อนลงรายละเอียด
3. **ลงซับ กราฟิก และปก** จับเวลาซับตามเสียง ตรวจชื่อและวรรณยุกต์ ใช้ฟอนต์ สี และโลโก้ตาม Brand CI แล้วเช็กความอ่านง่ายบนมือถือ
4. **ใส่ SFX และมิกซ์เสียง** วางเอฟเฟกต์ตามจังหวะภาพ เก็บเสียงพูด เอฟเฟกต์ และเพลงแยกแทร็ก ฟังให้เสียงพูดชัดตลอดคลิป
5. **ส่งออกและตรวจคุณภาพ** เปิดดูไฟล์ MP4 เต็มคลิป ให้คนตรวจอีกคนเช็กภาพ ซับ และเสียง จดเวลาของจุดแก้ แล้วส่งฉบับที่ผ่านให้เจ้าของงานอนุมัติ

ดูรายละเอียด วิธีส่งต่องาน และสกิลของแต่ละขั้นใน [คู่มือกระบวนการตัดคลิปสั้น](docs/short-video-editing-process.md)

## วิธีติดตั้งสกิล

1. เลือกบทบาทจาก agent_assignments ใน manifest
2. ติดตั้งทั้งโฟลเดอร์ของสกิลที่มีพาธอยู่ใน packages ผ่าน OpenBot Local Skills เลือกพาธตาม roles หากสกิลมีหลายรุ่น
3. เปิดใช้สกิลที่มากับ OpenBot ในเครื่องขององค์กรเอง สำหรับ Daily Brief และ Meeting Actions ให้ใช้ Marketplace และตรวจเงื่อนไขสิทธิ์การใช้งานก่อน
4. ตั้ง Brand CI บัญชี เครื่องมือ และข้อมูลรับรองขององค์กรในสภาพแวดล้อมขององค์กร

| สกิล | แหล่งติดตั้ง |
| --- | --- |
| brand-design-system-builder | [SKILL.md](skills/brand-design-system-builder/SKILL.md) |
| content-100x | [SKILL.md](skills/content-100x/SKILL.md) |
| content-strategist | [SKILL.md](skills/content-strategist/SKILL.md), [SKILL.md](variants/social-media-manager/content-strategist/SKILL.md) |
| creative-designer | [SKILL.md](skills/creative-designer/SKILL.md) |
| daily-brief | OpenBot Marketplace — Daily Brief |
| html-chrome | [SKILL.md](skills/html-chrome/SKILL.md) |
| meeting-actions | OpenBot Marketplace — Meeting Actions |
| openbot-data | OpenBot built-in |
| openbot-site-hosting | OpenBot built-in |
| openbot-skill-creator | OpenBot built-in |
| sfx-future-ui-auto | [SKILL.md](skills/sfx-future-ui-auto/SKILL.md) |
| short-video-storytelling-th | [SKILL.md](skills/short-video-storytelling-th/SKILL.md) |
| skill-repo-openbot | [SKILL.md](skills/skill-repo-openbot/SKILL.md) |
| social-growth | [SKILL.md](skills/social-growth/SKILL.md) |
| story-beats | [SKILL.md](skills/story-beats/SKILL.md) |
| talking-head-template | [SKILL.md](skills/talking-head-template/SKILL.md) |
| thai-python-output-on-windows | [SKILL.md](skills/thai-python-output-on-windows/SKILL.md) |
| thai-voice-tone-storyteller | [SKILL.md](skills/thai-voice-tone-storyteller/SKILL.md) |

## ส่วนที่ต้องจัดหาในเครื่องปลายทาง

- **Future UI SFX** มีขั้นตอน สคริปต์ และโครงคิวเสียง ใช้ชุดเสียง Sound/ ที่องค์กรมีสิทธิ์ใช้และแจกจ่ายตามเงื่อนไขของเจ้าของสิทธิ์ ไฟล์เสียงเดิมใช้ทดสอบภายใน
- **Talking Head Template** ใช้เป็นแนวทางออกแบบและตั้งโปรเจกต์ ต้องติดตั้งเครื่องมือและเอนจินตามสกิล และใช้คลิปตัวอย่างขององค์กรเอง
- **Content 100X** มีเวิร์กโฟลว์และเทมเพลตหลัก ให้เปิดเอกสารอบรมเพิ่มเติมจากแหล่งที่องค์กรเข้าถึงได้
- ไฟล์ต้นทางของสกิล OpenBot ที่ติดตั้งผ่านตัวแอปอยู่ตามแหล่งในตาราง
