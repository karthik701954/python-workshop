class Mobile:

    def __init__(self):
        pass

    def callings(self):
        print("invoking a calling function")

    def sms(self):
        print("invoking a SMS method ")

    def games(self):
        print("playing a games")

class samsaungM32_pro(Mobile):

    def cam(self):
        print("invoking cam method")

    def music(self):
        print("invoking a music method")

    def video(self):
        print("invoking video call method")

samsaung=samsaungM32_pro()
samsaung.music()
samsaung.cam()
samsaung.sms()
samsaung.video()
samsaung.games()


Mobile.callings()
Mobile.sms()
Mobile.games()




