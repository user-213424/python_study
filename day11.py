def save(path, text):
    with open(path, 'w', encoding='utf-8') as f:
        f.write(text)

def load(path):
    try:
        with open(path, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        return '文件不存在'

if __name__ == '__main__':
    p = r'D:\python_study\notes.txt'
    save(p, '第一行\n第二行\n')
    print(load(p))
    print(load(r'D:\python_study\none.txt'))
