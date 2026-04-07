import threading

class AsyncProcessor:

    def __init__(self):

        self.result=None

        self.lock=threading.Lock()

    def process(self,func,frame):

        thread=threading.Thread(

            target=self.run,

            args=(func,frame)

        )

        thread.daemon=True

        thread.start()

    def run(self,func,frame):

        result=func(frame)

        with self.lock:

            self.result=result

    def get(self):

        with self.lock:

            return self.result