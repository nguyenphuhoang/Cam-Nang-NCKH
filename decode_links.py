import os
import re
import urllib.parse

docs_dir = r"d:\OBSIDIAN_MASTER\SecondBrain_2026\NPH_brain_20260430\01 - Project\Website_NCKH\docs"

pattern = re.compile(r'\[([^\]]+)\]\(([^)]+\.md)\)')

for root, dirs, files in os.walk(docs_dir):
    for file in files:
        if file.endswith('.md'):
            filepath = os.path.join(root, file)
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            
            def repl(match):
                alias = match.group(1)
                target = match.group(2)
                # DECODE the target URL to restore spaces!
                decoded_target = urllib.parse.unquote(target)
                return f'[{alias}]({decoded_target})'
                
            new_content = pattern.sub(repl, content)
            
            if new_content != content:
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(new_content)

print("Đã gỡ bỏ URL Encoding, trả lại khoảng trắng nguyên thủy cho MkDocs!")
