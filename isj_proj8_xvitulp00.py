#!/usr/bin/env python3

import time
import asyncio
from threading import Thread
from multiprocessing import Process
from timeit import default_timer as timer

# Sleep operations simulate I/O bound tasks:
# - Perform 10000 sleep(0) calls
# - Each call causes an OS context switch
# - Dependent on OS scheduler
# - Threading and asyncio should be more efficient than multiprocessing
def simulate_io_bound_task():
    for i in range(10000): time.sleep(0)
    
async def simulate_async_io_bound_task():
    for i in range(10000): await asyncio.sleep(0)

# I operations simulate CPU bound tasks:
# - Perform pure computational operations (number multiplication)
# - Create a list of 1,000,000 squared numbers
# - These are CPU-bound operations (dependent on CPU performance)
# - No blocking operations
# - Multiprocessing should be more efficient than threading (due to Python's GIL)
def simulate_cpu_bound_task():
    lst = [i*i for i in range(1000000)]
    
async def simulate_async_cpu_bound_task():
    lst = [i*i for i in range(1000000)]

def use_multiprocessing(func):
    processes = []
    start_time = timer()
    
    for _ in range(100):
        p = Process(target=func)
        processes.append(p)
        p.start()
        
    for p in processes:
        p.join()
        
    end_time = timer()
    print(f"Multiprocessing {func.__name__} time: {end_time - start_time:.2f} seconds")

def use_threading(func):
    threads = []
    start_time = timer()
    
    for _ in range(100):
        t = Thread(target=func)
        threads.append(t)
        t.start()
        
    for t in threads:
        t.join()
        
    end_time = timer()
    print(f"Threading {func.__name__} time: {end_time - start_time:.2f} seconds")

async def use_asyncio(async_func):
    start_time = timer()
    
    tasks = []
    for _ in range(100):
        tasks.append(asyncio.create_task(async_func()))
    
    await asyncio.gather(*tasks)
    
    end_time = timer()
    print(f"Asyncio {async_func.__name__} time: {end_time - start_time:.2f} seconds")

if __name__ == "__main__":
    print("Testing I/O bound operations:")
    use_multiprocessing(simulate_io_bound_task)
    use_threading(simulate_io_bound_task)
    asyncio.run(use_asyncio(simulate_async_io_bound_task))
    
    print("\nTesting CPU bound operations:")
    use_multiprocessing(simulate_cpu_bound_task)
    use_threading(simulate_cpu_bound_task)
    asyncio.run(use_asyncio(simulate_async_cpu_bound_task))

