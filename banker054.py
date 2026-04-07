# Bagus Wiguna Herdiansyah 15-2024-054

def is_safe(processes, available, max_need, allocation):
    n = len(processes)
    m = len(available)

    need = [[max_need[i][j] - allocation[i][j] for j in range(m)] for i in range(n)]

    finish = [False] * n
    safe_seq = []
    work = available.copy()

    while len(safe_seq) < n:
        found = False
        for i in range(n):
            if not finish[i]:
                if all(need[i][j] <= work[j] for j in range(m)):
                    for j in range(m):
                        work[j] += allocation[i][j]
                    safe_seq.append(processes[i])
                    finish[i] = True
                    found = True
        if not found:
            print("❌ Sistem TIDAK aman (unsafe state)")
            return

    print("✅ Sistem AMAN")
    print("Safe Sequence:", " -> ".join(safe_seq))

processes = ["P0", "P1", "P2", "P3", "P4"]
available = [3, 3, 2]
max_need = [
    [7, 5, 3],
    [3, 2, 2],
    [9, 0, 2],
    [2, 2, 2],
    [4, 3, 3]
]
allocation = [
    [0, 1, 0],
    [2, 0, 0],
    [3, 0, 2],
    [2, 1, 1],
    [0, 0, 2]
]
is_safe(processes, available, max_need, allocation)