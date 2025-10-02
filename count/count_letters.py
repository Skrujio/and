import matplotlib.pyplot as plt

def is_russian_letter(c):
    return 'а' <= key <= 'я'

def is_english_letter(c):
    return 'a' <= key <= 'z'

def letter_stat(text):
    d = dict()
    for s in text.lower():
        if s == 'ё': s = 'е'
        if s.isalpha():
            if d.get(s, 0) == 0:
                d[s] = 1
            else:
                d[s] += 1
    return d

f = open('test', encoding='utf-8')
text = f.read()
d = letter_stat(text)
letter_count = sum(d.values())
ind = 0
for key, val in sorted(d.items(), key= lambda x: x[1], reverse=True):
    ind += 1
    lang = 'russian' if is_russian_letter(key) else 'english' if is_englis_letter(key) else 'other'
    print(f'{ind:4d}. {key} | {val:7d} | {val / letter_count: .5f} | {lang}')


d = dict(sorted(d.items(), key= lambda x: x[0]))

plt.figure(figsize=(14, 14))
plt.pie(x = d.values(), labels = d.keys())
plt.show()