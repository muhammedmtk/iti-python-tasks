class QueueOutOfRangeException(Exception):
    pass

class Queue:
    def __init__(self):
        self.queue = []
        
    def insert(self,value):
        self.queue.append(value)
        
    def pop(self):
        if self.is_empty():
            print("the queue is empty")
            return None
        return self.queue.pop(0)
    
    def is_empty(self):
        return len(self.queue) == 0
    
    

class ChildQueue(Queue):
    isinstance = {}
    
    def __init__(self,name,size):
        super().__init__()
        self.name = name
        self.size= size
        ChildQueue.isinstance[name]= self
        
    def insert(self,value):
        if len(self.queue) >= self.size:
            raise QueueOutOfRangeException(f"Queue '{self.name}' is full!")
        super().insert(value)
        
    @classmethod
    def get_queue_by_name(cls, name):
        return cls.isinstance.get(name, "Queue not found!")
    
    
q = ChildQueue("Test", 2)
q.insert("A")
q.insert("B")
print(q.pop()) 
print(ChildQueue.get_queue_by_name("Test").name)