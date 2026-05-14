from multiprocessing import Process, Queue
import time
import random

class Worker(Process):
    def __init__(self, queue):
        super().__init__()
        self.queue = queue

    def run(self):
        while True:
            task = self.queue.get()
            if task is None:
                break
            print(f"Worker {self.name} is processing task {task}")
            time.sleep(random.randint(1, 3))
            print(f"Worker {self.name} has completed task {task}")

class TaskQueue:
    def __init__(self):
        self.queue = Queue()

    def add_task(self, task):
        self.queue.put(task)

    def start_workers(self, num_workers):
        workers = []
        for _ in range(num_workers):
            worker = Worker(self.queue)
            worker.start()
            workers.append(worker)
        return workers

    def stop_workers(self, workers):
        for _ in range(len(workers)):
            self.queue.put(None)
        for worker in workers:
            worker.join()

def main():
    queue = TaskQueue()
    for i in range(10):
        queue.add_task(i)
    workers = queue.start_workers(5)
    time.sleep(10)
    queue.stop_workers(workers)

if __name__ == "__main__":
    main()