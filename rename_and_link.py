import os
import re

docs_dir = r"d:\OBSIDIAN_MASTER\SecondBrain_2026\NPH_brain_20260430\01 - Project\Website_NCKH\docs"

# Step 1: Build a mapping of old filenames to new safe filenames
rename_map = {}
for root, dirs, files in os.walk(docs_dir):
    for filename in files:
        if filename.endswith('.md'):
            # Create a safe url-friendly filename: replace spaces with hyphens
            safe_name = filename.replace(' ', '-').replace('%20', '-')
            # Ensure no double hyphens just in case
            safe_name = re.sub(r'-+', '-', safe_name)
            if filename != safe_name:
                rename_map[filename] = safe_name

# Step 2: Read all files, replace occurrences of old filenames in links with new safe filenames
pattern = re.compile(r'\[([^\]]+)\]\(([^)]+\.md)\)')

for root, dirs, files in os.walk(docs_dir):
    for filename in files:
        if filename.endswith('.md'):
            filepath = os.path.join(root, filename)
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            
            def repl(match):
                alias = match.group(1)
                target = match.group(2)
                # target might have spaces or be url-encoded. 
                # Let's decode it first just to match our map
                target_decoded = urllib.parse.unquote(target) if 'urllib' in globals() else target.replace('%20', ' ')
                
                # Check if it matches any old file name
                if target_decoded in rename_map:
                    new_target = rename_map[target_decoded]
                else:
                    new_target = target_decoded.replace(' ', '-').replace('%20', '-')
                    new_target = re.sub(r'-+', '-', new_target)
                return f'[{alias}]({new_target})'
                
            new_content = pattern.sub(repl, content)
            
            if new_content != content:
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(new_content)

# Step 3: Rename the actual files on disk
for old_name, new_name in rename_map.items():
    old_path = os.path.join(docs_dir, old_name)
    new_path = os.path.join(docs_dir, new_name)
    if os.path.exists(old_path):
        os.rename(old_path, new_path)

print("Đã đổi tên toàn bộ file sang chuẩn Web (không khoảng trắng) và cập nhật links!")
