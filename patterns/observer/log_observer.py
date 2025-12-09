from .observer import Observer

class LogObserver(Observer):
    def update(self, message):
        print(f"[LOG] {message}")
