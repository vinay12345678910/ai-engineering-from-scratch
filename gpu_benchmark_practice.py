import time
import torch
from statistics import median

# Matrix size
size = 100

# Create CPU tensors
a_cpu = torch.randn(size, size)
b_cpu = torch.randn(size, size)

print(f"Matrix size: {size} x {size}")

# CPU warm-up
for _ in range(3):
    a_cpu @ b_cpu

# CPU benchmark
cpu_times = []

for _ in range(10):
    start = time.perf_counter()
    c_cpu = a_cpu @ b_cpu
    cpu_times.append(time.perf_counter() - start)

cpu_time = median(cpu_times)

print(f"CPU: {cpu_time * 1_000_000:.2f} us")

# Check GPU availability
if torch.cuda.is_available():

    print(f"GPU: {torch.cuda.get_device_name(0)}")

    # Transfer tensors to GPU
    a_gpu = a_cpu.to("cuda")
    b_gpu = b_cpu.to("cuda")

    # GPU warm-up
    for _ in range(3):
        a_gpu @ b_gpu

    torch.cuda.synchronize()

    # GPU benchmark
    gpu_times = []

    for _ in range(10):
        start = time.perf_counter()
        c_gpu = a_gpu @ b_gpu
        torch.cuda.synchronize()
        gpu_times.append(time.perf_counter() - start)

    gpu_time = median(gpu_times)

    print(f"GPU: {gpu_time * 1_000_000:.2f} us")

    # Calculate speedup
    speedup = cpu_time / gpu_time

    print(f"Speedup: {speedup:.2f}x")

else:
    print("GPU is not available")
