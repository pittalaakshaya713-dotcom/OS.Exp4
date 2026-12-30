n = 4

pid = ["P1", "P2", "P3", "P4"]
at = [0, 1, 2, 3]
bt = [5, 3, 8, 6]
pr = [2, 3, 1, 4]

ct = [0] * n
wt = [0] * n
tat = [0] * n

remaining = list(range(n))
time = 0

while remaining:

    available = [i for i in remaining if at[i] <= time]

    if not available:
        time = min(at[i] for i in remaining)
        continue

    shortest = min(available, key=lambda i: bt[i])

    time += bt[shortest]

    ct[shortest] = time
    tat[shortest] = ct[shortest] - at[shortest]
    wt[shortest] = tat[shortest] - bt[shortest]

    remaining.remove(shortest)

print("\nSJF CPU SCHEDULING\n")

print("PID\tAT\tBT\tPR\tCT\tWT\tTAT")

for i in range(n):
    print(pid[i], "\t", at[i], "\t", bt[i],
          "\t", pr[i], "\t", ct[i],
          "\t", wt[i], "\t", tat[i])

print("\nAverage WT:", sum(wt) / n)
print("Average TAT:", sum(tat) / n)