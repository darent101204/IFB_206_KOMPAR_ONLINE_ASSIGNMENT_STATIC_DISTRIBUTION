import multiprocessing
import time
import math

def is_prime(n):
    if n < 2:
        return False
      
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
          
    return True
def worker(start, end, process_id, result_queue):
    start_time = time.time()
    prime_count = 0
    
    for number in range(start, end):
        if is_prime(number):
            prime_count += 1

    end_time = time.time()
    execution_time = end_time - start_time
    
    result_queue.put({
        "process_id": process_id,
        "range": f"{start} - {end}",
        "prime_count": prime_count,
        "execution_time": execution_time
    })

if __name__ == "__main__":
    total_numbers = 200000
    num_processes = 4
    chunk_size = total_numbers // num_processes
    processes = []
    result_queue = multiprocessing.Queue()
    total_start = time.time()

    for i in range(num_processes):
        start = i * chunk_size

        if i == num_processes - 1:
            end = total_numbers
        else:
            end = (i + 1) * chunk_size

        p = multiprocessing.Process(
            target=worker,
            args=(start, end, i + 1, result_queue)
        )
        processes.append(p)
        p.start()

    for p in processes:
        p.join()

    total_end = time.time()

    print("\n===== HASIL DISTRIBUTED COMPUTING =====\n")
    results = []
    while not result_queue.empty():
        results.append(result_queue.get())
        
    results.sort(key=lambda x: x['process_id'])
    total_prime = 0
    
    for result in results:

        print(f"Process {result['process_id']}")
        print(f"Range Data     : {result['range']}")
        print(f"Jumlah Prima   : {result['prime_count']}")
        print(f"Execution Time : {result['execution_time']:.4f} detik")
        print("-" * 40)
        total_prime += result['prime_count']

    print(f"Total Bilangan Prima : {total_prime}")
    print(f"Total Execution Time : {total_end - total_start:.4f} detik")