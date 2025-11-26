class Notification:

    def get_notification(self):
        pass

class Instgram(Notification):

    def get_notification(self):
        print("notification from the instagram")

class facebook(Notification):

    def get_notification(self):
        print("notification from the facebook")

obj=facebook()
obj.get_notification()
obj1=Instgram()
obj1.get_notification()
