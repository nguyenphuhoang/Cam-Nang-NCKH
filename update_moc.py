import os
import re

docs_dir = r"d:\OBSIDIAN_MASTER\SecondBrain_2026\NPH_brain_20260430\01 - Project\Website_NCKH\docs"
moc_file = os.path.join(docs_dir, "Pham_Thu_MOC.md")

days_links = []
for filename in os.listdir(docs_dir):
    if '30-ngay-NCKH' in filename and filename.endswith('.md'):
        # Extract day number
        match = re.search(r'Ngay-(\d+)-', filename)
        if match:
            day_num = int(match.group(1))
            
            # Extract title part after day
            title_part = filename[match.end():-3]
            # Make a readable title
            readable_title = title_part.replace('-', ' ')
            
            days_links.append((day_num, f"- [Ngày {day_num}: {readable_title}]({filename})"))

days_links.sort()

new_section = "## 📅 SERIES: 30 NGÀY NCKH (CHỦ ĐẠO)\n" + "\n".join(link for _, link in days_links) + "\n"

with open(moc_file, 'r', encoding='utf-8') as f:
    content = f.read()

# Replace between ## 📅 SERIES: 30 NGÀY NCKH (CHỦ ĐẠO) and ---
pattern = re.compile(r'## 📅 SERIES: 30 NGÀY NCKH \(CHỦ ĐẠO\).*?(?=---)', re.DOTALL)
new_content = pattern.sub(new_section + "\n", content)

with open(moc_file, 'w', encoding='utf-8') as f:
    f.write(new_content)

print("Đã cập nhật MOC với đủ 30 ngày!")
