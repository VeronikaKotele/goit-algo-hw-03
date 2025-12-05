def move_disk(source, target, rods):
    disk = rods[source].pop()
    rods[target].append(disk)
    print(f"Перемістити диск з {source} на {target}: {disk}")

def Tower_of_Hanoi(n, source, target, auxiliary, rods):
    print(f"Проміжний стан: {rods}")
    if n == 1:
        print(f"Перемістити диск з {source} на {target}: 1")
        rods[target].append(rods[source].pop())
        return
    
    move_disk(source, target, rods)
    Tower_of_Hanoi(n - 1, source, auxiliary, target, rods)

    move_disk(source, target, rods)
    Tower_of_Hanoi(n - 1, auxiliary, target, source, rods)
    
if __name__ == "__main__":
    num_disks = int(input("Введіть кількість дисків: "))
    rods = {'A': list(range(num_disks, 0, -1)), 'B': [], 'C': []}
    Tower_of_Hanoi(num_disks, 'A', 'C', 'B', rods)  # A, B and C are names of rods