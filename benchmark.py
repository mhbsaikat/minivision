# import time

# start = time.perf_counter()
# total = 0

# for i in range(1000000):
#     total += i

# end = time.perf_counter()
# latency = (end - start) * 1000

# print("Result:", total)
# print(f"latency: {latency:.4f} ms")


import time, statistics

latencies = []
itertation = 20

for run in range(itertation):
    start = time.perf_counter()
    total = 0
    for i in range(1000000):
        total += i
    end = time.perf_counter()

    latency = (end - start)*1000
    latencies.append(latency)
    print(f"Run{run +1}:latency:{latency:.4f}ms")

print("Benchmark result")
print("------------------")

print(f"Iterations: {itertation}")
print(f"Minimum: {min(latencies):.4f} ms")
print(f"Maximum: {max(latencies):.4f} ms")
print(f"Mean: {statistics.mean(latencies):.4f} ms")
print(f"Median: {statistics.median(latencies):.4f} ms")
print(f"Std Dev: {statistics.stdev(latencies):.4f} ms")

