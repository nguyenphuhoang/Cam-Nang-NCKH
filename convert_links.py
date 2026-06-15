import os
import re
import urllib.parse

docs_dir = r"d:\OBSIDIAN_MASTER\SecondBrain_2026\NPH_brain_20260430\01 - Project\Website_NCKH\docs"

# Pattern for Obsidian links [[target|alias]]
pattern1 = re.compile(r'\[\[([^|\]]+)\|([^\]]+)\]\]')
# Pattern for Obsidian links [[target]]
pattern2 = re.compile(r'\[\[([^\]]+)\]\]')

for root, dirs, files in os.walk(docs_dir):
    for file in files:
        if file.endswith('.md'):
            filepath = os.path.join(root, file)
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            
            original_content = content
            
            # Function to encode target URL
            def repl1(match):
                target = match.group(1).strip()
                alias = match.group(2).strip()
                if not target.endswith('.md'):
                    target += '.md'
                return f'[{alias}]({urllib.parse.quote(target)})'
                
            content = pattern1.sub(repl1, content)
            
            def repl2(match):
                target = match.group(1).strip()
                alias = target
                if not target.endswith('.md'):
                    target += '.md'
                return f'[{alias}]({urllib.parse.quote(target)})'
                
            content = pattern2.sub(repl2, content)
            
            if content != original_content:
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(content)

print("Done encoding links.")
