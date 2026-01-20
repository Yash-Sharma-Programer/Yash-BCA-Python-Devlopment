def mux(n):
    result = ""
    for i in range(1, 11):
        mul = n * i
        line = f"{n} X {i} = {mul}"
        print(line)
        result += line + "\n"
    return result


for i in range(2, 21):
    table = mux(i)
    with open(f"Tables/Table_{i}", "a") as f:
        f.write(table + "\n")
