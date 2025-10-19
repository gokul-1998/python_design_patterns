from threading import Thread,Lock
import time

class Singleton(type):
    _instances = {}
    _lock = Lock()
    
    def __call__(cls, *args, **kwargs):
        with cls._lock:
            if cls not in cls._instances:
                cls._instances[cls] = super(Singleton, cls).__call__(*args, **kwargs)
                time.sleep(3)
        return cls._instances[cls]

class NetworkDriver(metaclass=Singleton):
    def log(self):
        print(f"Logging...{self}")
        

def create_singleton():
    singleton=NetworkDriver()
    singleton.log()
    return singleton


    

if __name__ == "__main__":
    # single thread
    # s1=create_singleton()
    # s2=create_singleton()
    # these will create the same instance, or the same object

    # multi thread
    p1=Thread(target=create_singleton)
    p2=Thread(target=create_singleton)
    p1.start()
    p2.start()
    p1.join()
    p2.join()
    
    