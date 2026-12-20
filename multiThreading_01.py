# 1. Create a function called download_file().
# 2. It should accept a filename as an argument.
# 3. Print Downloading filename....
# 4. Simulate downloading using time.sleep(2).
# 5. Print filename downloaded!.
# 6. Create 10 threads, one for each file.
# 7. Start all 10 threads.
# 8. Use join() to ensure all downloads finish before printing All downloads completed!.


import time
import threading

start=time.perf_counter()

def download_file(filename):
    print(f"Downloading {filename}....")
    time.sleep(2)
    print(f"{filename} Downloaded.")

threads=[]
for i in range(10):
    t=threading.Thread(target=download_file,args=[f"File {i}"])
    threads.append(t)
    t.start()

for thread in threads:
    thread.join()

finish=time.perf_counter()
print(f"All files Downlaoded in {finish-start} second(s)")

