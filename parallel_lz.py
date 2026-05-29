import threading
import multiprocessing
import random
import asyncio

def worker_threading(event:threading.Event, thread_number: int):
    print(f'Поток {thread_number} ожидает начала')
    event.wait() #приостанавливает работу потока до тех пор, пока не будет вызван метод set для данного потока
    print(f'Поток {thread_number} начал работу')
    print(f'Поток {thread_number} закончил работу')

def go_worker_threading():
    event = threading.Event()
    threads = []
    for i in range(1,11):
        t = threading.Thread(target=worker_threading, args=(event, i))
        threads.append(t)
        t.start()

    event.set() #начинают выполняться все потоки

    for t in threads:
        t.join() #приостанавливает основной поток, пока не выполниться этот


def worker_multi(shared_dict, process_id, num_items):
    for i in range(num_items):
        key = f"proc_{process_id}_item_{i}" #присваем для каждого ключа индивидуальный номер
        value = random.randint(1, 10)
        shared_dict[key] = value
        print(f"[Процесс {process_id}] Добавил {key} = {value}")
    print(f"[Процесс {process_id}] Завершил заполнение")

def go_worker_multi():
    manager = multiprocessing.Manager() #создаётся серверный процесс, которой обрабатывает все дочерние процессы
    shared_dict = manager.dict() #создаётся словарь
    
    num_processes = 3 #количество процессов
    items_per_process = 5 #количество элементов, которые добавит каждый процесс в словарь
    processes = [] #лист для процессов
    
    for i in range(1, num_processes + 1):
        p = multiprocessing.Process(target=worker_multi, args=(shared_dict, i, items_per_process))
        processes.append(p) #сохраняем созданный процесс в лист
        p.start() #запускаем его
    
    for p in processes:
        p.join() #приостанавливает главный процесс, пока не выполниться этот
    
    for key, value in shared_dict.items():
        print(f"{key}: {value}")
    
    manager.shutdown() #завершаем серверный процесс

async def periodic_task(): 
    print("Выполняется периодическая задача") #показываю бурную деятельность

async def go_periodic_task():
    print("Программа запущена. Будет работать 20 секунд, задача выполняется каждые 2 секунды.")
    start_time = asyncio.get_event_loop().time() #фиксируем время начала выполненяи ф-ции
    elapsed = 0 #количесво прошедших секунд
    
    while elapsed < 20:
        await periodic_task()
        await asyncio.sleep(2)
        elapsed = asyncio.get_event_loop().time() - start_time
    
    print("Программа завершена (прошло 20 секунд).")