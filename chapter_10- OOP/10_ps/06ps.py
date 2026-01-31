# Can you change the slf-parameter inside a class to something else (say
# “harry”). Try changing slf to “slf” or “harry” and see the effects.

from random import randint #use of from keyword

class Train:
    def __init__(slf,trainNo):
        slf.trainNo=trainNo
    def book(slf, fro, to):
        print(f"Ticket is booked in Train No. {slf.trainNo} from {fro} to {to} .")

    def getStatus(slf, fro, to):
        print(f"Train No. {slf.trainNo} running on time .")

    def getFare(slf, fro, to):
        print(f"Ticket fare in Train No. {slf.trainNo} from {fro} to {to} is {randint(2567844,25678989)} .")

t=Train(12365)

t.book("Delhi","Himachal")
t.getFare("Delhi","Himachal")
t.getStatus("Delhi","Himachal")


#kuchh bhi nahi hoga 