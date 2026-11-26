def make_resume(text):
    lines = text.splitlines()
    name = lines[0].strip().split('：')[1]
    address = lines[1].strip().split('：')[1]
    birthday = lines[2].strip().split('：')[1]
    shokureki = []
    for line in lines[3:]:
        parts = line.split(' ')
        shokureki.append(parts[0] + '：' + parts[1] + ' ' + parts[2])
    shokureki_text = '\n'.join(shokureki)

    with open('template.txt', encoding='utf-8') as f:
        template = f.read()

    result = template.format(name=name, address=address, birthday=birthday, shokureki=shokureki_text)
    return name, result
