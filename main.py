import parallel_lz
import asyncio

def main():
    parallel_lz.go_worker_threading()
    parallel_lz.go_worker_multi()
    asyncio.run(parallel_lz.go_periodic_task())


if __name__ == "__main__":
    main()