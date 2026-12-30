n = 4

pid = ["P1", "P2", "P3", "P4"]
at = [0, 1, 2, 3]
bt = [5, 3, 8, 6]
pr = [2, 3, 1, 4]

ct = [0] * n
wt = [0] * n
tat = [0] * n

time = 0

for i in range(n):

    if time < at[i]:
        time = at[i]

    time = time + bt[i]

    ct[i] = time
    tat[i] = ct[i] - at[i]
    wt[i] = tat[i] - bt[i]

print("\nFCFS CPU SCHEDULING\n")

print("PID\tAT\tBT\tPR\tCT\tWT\tTAT")

for i in range(n):
    print(pid[i], "\t", at[i], "\t", bt[i],
          "\t", pr[i], "\t", ct[i],
          "\t", wt[i], "\t", tat[i])

avg_wt = sum(wt) / n
avg_tat = sum(tat) / n

print("\nAverage WT:", avg_wt)
print("Average TAT:", avg_tat)