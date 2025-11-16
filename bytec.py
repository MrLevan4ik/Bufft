def bytec(bc):
    memory = {}
    ip = 0  # Instruction Pointer
    # stack не используется, но оставим его для возможного будущего расширения
    while ip < len(bc):
        op = bc[ip]
        cmd = op[0]
        if cmd == "PUB":
            if op[1] == "INT": print(int(memory[op[2]]), end=" ")
            elif op[1] == "STR": print(str(memory[op[2]]), end=" ")
            elif op[1] == "VAL": print(" ".join(map(str, op[2:])), end=" ")
            elif op[1] == "NL": print()
        elif cmd == "INT": memory[op[1]] = int(op[2])
        elif cmd == "STR": memory[op[1]] = " ".join(op[2:])  # Добавляем пробелы между словами в строке
        elif cmd == "ARR": memory[op[1]] = list(map(int, op[2:]))
        elif cmd == "ADD":
            try:
                value = int(op[2])
            except ValueError:
                if op[2] not in memory:
                    print(f"Ошибка: Переменная {op[2]} не найдена")
                    return
                value = int(memory[op[2]])
            if op[1] not in memory:
                print(f"Ошибка: Переменная {op[1]} не найдена")
                return
            memory[op[1]] += value
        elif cmd == "SUB":
            try:
                value = int(op[2])
            except ValueError:
                if op[2] not in memory:
                    print(f"Ошибка: Переменная {op[2]} не найдена")
                    return
                value = int(memory[op[2]])
            if op[1] not in memory:
                print(f"Ошибка: Переменная {op[1]} не найдена")
                return
            memory[op[1]] -= value
        elif cmd == "MUL":
            try:
                value = int(op[2])
            except ValueError:
                if op[2] not in memory:
                    print(f"Ошибка: Переменная {op[2]} не найдена")
                    return
                value = int(memory[op[2]])
            if op[1] not in memory:
                print(f"Ошибка: Переменная {op[1]} не найдена")
                return
            memory[op[1]] *= value
        elif cmd == "DIV":
            try:
                value = int(op[2])
            except ValueError:
                if op[2] not in memory:
                    print(f"Ошибка: Переменная {op[2]} не найдена")
                    return
                value = int(memory[op[2]])
            if op[1] not in memory:
                print(f"Ошибка: Переменная {op[1]} не найдена")
                return
            if value == 0:
                print("Ошибка: Деление на ноль")
                return
            memory[op[1]] /= value
        elif cmd == "REA":
            if op[1] == "INT":
                try: memory[op[2]] = int(input())
                except: return 1
            elif op[1] == "STR":
                try: memory[op[2]] = str(input())
                except: return 1
        elif cmd == "MIF":  # Если var1 > var2
            if op[1] not in memory or op[2] not in memory:
                print(f"Ошибка: Одна из переменных ({op[1]}, {op[2]}) не найдена")
                return

            # Новая логика MIF/ELSE/END
            if memory[op[1]] <= memory[op[2]]:
                # Условие ложно, ищем соответствующий ELSE или END
                nesting_level = 1
                while ip < len(bc) - 1:
                    ip += 1
                    next_cmd = bc[ip][0]
                    if next_cmd == "MIF":
                        nesting_level += 1
                    elif next_cmd == "END":
                        nesting_level -= 1
                        if nesting_level == 0:
                            break  # Найден конец нашего блока MIF
                    elif next_cmd == "ELSE" and nesting_level == 1:
                        break  # Найден ELSE нашего уровня
        elif cmd == "ELSE":
            # Если мы дошли до ELSE, значит, условие MIF было истинным.
            # Нам нужно пропустить блок ELSE и перейти к END.
            nesting_level = 1
            while ip < len(bc) - 1:
                ip += 1
                next_cmd = bc[ip][0]
                if next_cmd == "MIF":
                    nesting_level += 1
                elif next_cmd == "END":
                    nesting_level -= 1
                    if nesting_level == 0:
                        break # Найден конец нашего блока
        elif cmd == "END":
            # Просто продолжаем выполнение
            pass

        ip += 1  # Увеличиваем ip по умолчанию после каждой команды
