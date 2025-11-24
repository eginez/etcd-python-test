import etcd3
import random
from concurrent.futures import ProcessPoolExecutor
import concurrent.futures

HOST = "localhost"
NUM_PROC = 5


def _main(num: int):
    try:
        client = etcd3.Etcd3Client(host=HOST)
        with client.lock(name="update-db", ttl=30) as lock:
            i = random.randint(0, 100)
            print(f"acquired from {num}, {lock.name}")
            client.put("/critical/key", str(i))
            print(f"wrote {i}")
        print("finished")
    except Exception as e:
        print(f"Process {num} error: {e}")


if __name__ == "__main__":
    with ProcessPoolExecutor() as pool:
        futs = [pool.submit(_main, i) for i in range(NUM_PROC)]
        done, not_done = concurrent.futures.wait(futs)
    print(f"Ending with completed {len(done)}  and not completed {len(not_done)}")
