from database.DAO import DAO


class Model:
    def __init__(self):
        pass

    def getAllYears(self):
        return DAO.getAllYears()

    def getAllRetailers(self):
        return DAO.getAllRetailers()

    def getAllBrand(self):
        return DAO.getAllBrand()

    def getTopVendite(self, anno, brand, retailer):
        return DAO.getTopVendite(anno, brand, retailer)

    def getAnalizzaVendite(self, anno, brand, retailer):
        return DAO.getAnalizzaVendite(anno, brand, retailer)