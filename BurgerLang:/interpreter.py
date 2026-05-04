
def run_burgerlang(program, input_data=""):

    burgers = {
        "БИГ ТЕЙСТИ": {"калории": 850, "вес": 320, "белки": 35, "жиры": 42, "углеводы": 55, "цена": 299.00},
        "БИГ СПЕШЛ": {"калории": 720, "вес": 290, "белки": 32, "жиры": 38, "углеводы": 48, "цена": 249.00},
        "ЧИЗБУРГЕР": {"калории": 450, "вес": 180, "белки": 22, "жиры": 24, "углеводы": 35, "цена": 0.00},
    }

    # Brainfuck mapping
    def parse_addons(s):
        out = []

        for part in s.split():
            if "(" not in part:
                continue

            name = part[:part.find("(")]
            val = part[part.find("(")+1:part.find(")")]

            if not val:
                continue

            sign = val[0]
            num = val.count(sign)

            cmd = None

            if name == "СОЛЬ":
                cmd = "+" if sign == "+" else "-"
            elif name == "КЕТЧУП":
                cmd = ">" if sign == "+" else "<"
            elif name == "СОУС":
                cmd = "<"
            elif name == "КОТЛЕТА":
                cmd = "+"
            elif name == "ЧЕК":
                cmd = "."
            elif name == "КУПОН":
                cmd = ","
            elif name == "СБОРКА":
                cmd = "[" if sign == "+" else "]"

            if cmd:
                out.append(cmd * num)

        return "".join(out)

    def extract_name(line):
        for q in ['"', "'"]:
            if f'find_{q}' in line:
                a = line.find(q) + 1
                b = line.find(q, a)
                return line[a:b]
        return None

    bf = []
    output = []
    pointer = 0
    memory = {0: 0}
    input_pos = 0
    find_output = []

    in_program = False

    for line in program.splitlines():
        line = line.strip()

        if "ПРОГРАММНЫЙ БЛОК" in line:
            in_program = True
            continue

        if in_program and "--------------------------------" in line:
            in_program = False
            continue

        if in_program:
            if "|" in line:
                bf.append(parse_addons(line.split("|")[1]))
            else:
                bf.append(parse_addons(line))

        if "find_" in line:
            name = extract_name(line)
            if name in burgers:
                b = burgers[name]
                find_output.append(
                    f"{name}\n"
                    f"  Калории: {b['калории']}\n"
                    f"  Вес: {b['вес']} г\n"
                    f"  Б:Ж:У {b['белки']}/{b['жиры']}/{b['углеводы']}\n"
                )
            else:
                find_output.append(f"Бургер '{name}' не найден")

    program_bf = "".join(bf)

    # =========================
    # BF EXECUTION
    # =========================
    stack = {}
    br = []

    for i, c in enumerate(program_bf):
        if c == "[":
            br.append(i)
        elif c == "]":
            o = br.pop()
            stack[o] = i
            stack[i] = o

    i = 0
    while i < len(program_bf):

        c = program_bf[i]
        memory.setdefault(pointer, 0)

        if c == ">":
            pointer += 1
        elif c == "<":
            pointer -= 1
        elif c == "+":
            memory[pointer] = (memory[pointer] + 1) % 256
        elif c == "-":
            memory[pointer] = (memory[pointer] - 1) % 256
        elif c == ".":
            output.append(chr(memory[pointer]))
        elif c == ",":
            if input_pos < len(input_data):
                memory[pointer] = ord(input_data[input_pos])
                input_pos += 1
        elif c == "[":
            if memory[pointer] == 0:
                i = stack[i]
        elif c == "]":
            if memory[pointer] != 0:
                i = stack[i]

        i += 1

    result = []

    if find_output:
        result.append("\n".join(find_output))

    if output:
        result.append("".join(output))

    return "\n".join(result)