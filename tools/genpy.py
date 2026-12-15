import re, json, sys
from pypinyin import lazy_pinyin, Style, pinyin
from pypinyin.seg.mmseg import seg
s = open(sys.argv[1], encoding='utf-8').read()
runs = set(re.findall(r'[一-龥]+', s))
words, chars = {}, {}
for r in runs:
    for w in seg.cut(r):
        if len(w) >= 2:
            words[w] = ''.join(lazy_pinyin(w, style=Style.TONE))
for c in set(re.findall(r'[一-龥]', s)):
    chars[c] = lazy_pinyin(c, style=Style.TONE)[0]
json.dump({'words': words, 'chars': chars}, open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print(len(words), len(chars))
print(' '.join(f'{k}:{v}' for k, v in sorted(words.items())))
