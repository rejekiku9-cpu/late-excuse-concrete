import os

os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8') as f:
    f.write("My neighbor was pouring concrete and I had predicted the rain in March, so I stayed to watch myself be right.")