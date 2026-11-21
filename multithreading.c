import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor

urls = [
    "https://www.python.org",
    "https://www.wikipedia.org",
    "https://www.github.com",
    "https://www.example.com",
    "https://www.mozilla.org",
]

def fetch(url):
    with urllib.request.urlopen(url, timeout=10) as response:
        data = response.read()
    return url, len(data)

# 1. Sequential: one page at a time
start = time.perf_counter()
for url in urls:
    u, size = fetch(url)
    print(f"{u}: {size} bytes")
sequential_time = time.perf_counter() - start
print(f"Sequential took {sequential_time:.2f}s\n")

# 2. Threaded: all pages at once
start = time.perf_counter()
with ThreadPoolExecutor(max_workers=5) as executor:
    for u, size in executor.map(fetch, urls):
        print(f"{u}: {size} bytes")
threaded_time = time.perf_counter() - start
print(f"Threaded took {threaded_time:.2f}s")

print(f"\nSpeedup: {sequential_time / threaded_time:.1f}x faster")