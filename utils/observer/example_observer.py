from utils.observer.observer import Observer


class MegaObserver(Observer):
    def update(self, message):
        print(message)
