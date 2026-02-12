class Patient:
    def __init__(self, first, last, age, illness, severity, arrival_order):
        self.first = first
        self.last = last
        self.age = int(age)
        self.illness = illness
        self.severity = int(severity)
        self.arrival = arrival_order

    def __repr__(self):
        return f"Patient({self.last}, {self.first}\nSeverity: {self.severity}\nAge: {self.age}\nArrival Time: {self.arrival})"
    
    def __lt__(self, other):
        return (self.severity, self.age, -self.arrival) < (other.severity, other.age, -other.arrival)
    
