# Write a Class ‘Train’ which has methods to book a ticket, get status (no of seats)
# and get fare information of train running under Indian Railways.

# GOOD QUESTION
from random import randint #use of from keyword

class Train:
    def __init__(self,trainNo):
        self.trainNo=trainNo
    def book(self, fro, to):
        print(f"Ticket is booked in Train No. {self.trainNo} from {fro} to {to} .")

    def getStatus(self, fro, to):
        print(f"Train No. {self.trainNo} running on time .")

    def getFare(self, fro, to):
        print(f"Ticket fare in Train No. {self.trainNo} from {fro} to {to} is {randint(2567844,25678989)} .")

t=Train(12365)

t.book("Delhi","Himachal")
t.getFare("Delhi","Himachal")
t.getStatus("Delhi","Himachal")