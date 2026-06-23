import datetime
from dataclasses import dataclass


@dataclass
class Vendita:
    data: datetime
    tot: float
    ret: int
    prod: int

    def __hash__(self):
        return hash(self.data)

    def __eq__(self, other):
        return self.data == other.data
    def __str__(self):
        return f"Data: {self.data}; Ricavo: {self.tot}; Retailer: {self.ret}; Product: {self.prod}"

