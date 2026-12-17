import sys

input = sys.stdin.buffer.readline

t = int(input())
answers = []

for _ in range(t):
    n = int(input())
    a = sorted(map(int, input().split()))

    median = a[n // 2]

    cost = sum(abs(x - median) for x in a)
    operations = a[-1] - a[0]

    answers.append(f"{cost} {operations}")

print("\n".join(answers))
