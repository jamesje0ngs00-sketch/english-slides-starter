import json, sys
p = json.load(open('prompts.json', encoding='utf-8'))
n, extra = sys.argv[1], sys.argv[2]
size = 'square image (1024x1024)' if n.startswith('portrait_') else 'landscape image (1536x1024)'
lay = p['_layout_portrait'] if n.startswith('portrait_') else (p['_layout_key'] if n == 'keyart' else p['_layout'])
s = ('The first three attached images are STYLE REFERENCES (drawing technique only). Use your image generation tool to create ONE new '
     + size + '. Do not run any shell commands.\n\n' + p['_style'] + '\n\n' + p['_cast'] + '\n\n' + lay + '\n\nSCENE: ' + p['items'][n])
if extra.strip():
    s += '\n\nThe next attached image(s) are earlier pictures of this same series: keep the same characters looking EXACTLY the same (same faces, hair, clothes, line style).'
print(s)
