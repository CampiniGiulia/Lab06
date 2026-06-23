from database.DB_connect import DBConnect
from model.vendite import Vendita


class DAO():
    def __init__(self):
        pass

    @staticmethod
    def getAllYears():
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """SELECT DISTINCT YEAR(gds.`Date` ) as anno
                    FROM go_daily_sales gds """

        cursor.execute(query)

        for row in cursor:
            result.append(row["anno"])

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def getAllBrand():
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """SELECT DISTINCT gp.Product_brand as brand
                    FROM go_products gp """

        cursor.execute(query)

        for row in cursor:
            result.append(row["brand"])

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def getAllRetailers():
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """SELECT DISTINCT gr.Retailer_name as retailer
                    FROM go_retailers gr 
                    order by retailer """

        cursor.execute(query)

        for row in cursor:
            result.append(row["retailer"])

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def getTopVendite(anno, brand, retailer):
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """SELECT gds.`Date` as data, gds.Unit_sale_price *gds.Quantity as tot, gr.Retailer_code as ret, gp.Product_number as prod
                    FROM go_daily_sales gds, go_products gp, go_retailers gr 
                    WHERE gds.Retailer_code = gr.Retailer_code 
                    and gds.Product_number = gp.Product_number 
                    and year(gds.`Date`) = COALESCE(%s, year(gds.`Date`))
                    and gp.Product_brand = COALESCE(%s, gp.Product_brand)
                    and gr.Retailer_name = COALESCE(%s, gr.Retailer_name )
                    order by tot desc
                    limit 5"""

        cursor.execute(query, (anno, brand, retailer))

        for row in cursor:
            result.append(Vendita(**row))

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def getAnalizzaVendite(anno, brand, retailer):
        conn = DBConnect.get_connection()



        cursor = conn.cursor(dictionary=True)
        query = """SELECT sum(gds.Unit_sale_price *gds.Quantity) as  tot, count(distinct gr.Retailer_code) as ret, count(distinct gp.Product_number ) as prod, count(*) as vendite
                    FROM go_daily_sales gds, go_products gp, go_retailers gr 
                    WHERE gds.Retailer_code = gr.Retailer_code 
                    and gds.Product_number = gp.Product_number 
                    and year(gds.`Date`) = COALESCE(%s, year(gds.`Date`))
                    and gp.Product_brand = COALESCE(%s, gp.Product_brand)
                    and gr.Retailer_name = COALESCE(%s, gr.Retailer_name)"""

        cursor.execute(query, (anno, brand, retailer))

        for row in cursor:
            result = (row["tot"], row["ret"], row["prod"], row["vendite"])

        cursor.close()
        conn.close()
        return result