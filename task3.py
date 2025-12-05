def move_disk(source, target, rods):
    disk = rods[source].pop()
    rods[target].append(disk)
    print(f"Перемістити диск з {source} на {target}: {disk}")
    print(f"Проміжний стан: {rods}")

def Tower_of_Hanoi(n, source, target, auxiliary, rods):
    if n == 1:
        move_disk(source, target, rods)
        return
    
    Tower_of_Hanoi(n - 1, source, auxiliary, target, rods)
    move_disk(source, target, rods)
    Tower_of_Hanoi(n - 1, auxiliary, target, source, rods)
    
if __name__ == "__main__":
    num_disks = int(input("Введіть кількість дисків: "))
    rods = {'A': list(range(num_disks, 0, -1)), 'B': [], 'C': []}
    print(f"Початковий стан: {rods}")
    Tower_of_Hanoi(num_disks, 'A', 'C', 'B', rods)  # A, B and C are names of rods