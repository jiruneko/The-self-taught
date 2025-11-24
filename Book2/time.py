import time

start = time.time()
for i in range(1, 6):
    print(i)
end = time.time()
print(end - start)

count = 0
for i in range(1, 6):
    print(i)
    count += 1