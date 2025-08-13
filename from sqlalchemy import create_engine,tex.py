from sqlalchemy import create_engine,text
import pymysql
import pandas as pd



# Sql- Configuration ===

conn = create_engine("mysql+pymysql://root:123456@127.0.0.1/cars")
target = create_engine("mysql+pymysql://root:123456@127.0.0.1/")
target1 = create_engine("mysql+pymysql://root:123456@127.0.0.1/myyy")

mycursor = target.connect()

try:
    def read_data():
        car = pd.read_sql("SELECT * FROM car_data",conn)
        insurance = pd.read_sql("SELECT * FROM insurance_data",conn)
        owners = pd.read_sql("SELECT * FROM owners_data",conn)
        sales = pd.read_sql("SELECT * FROM sales_data",conn)
        services = pd.read_sql("SELECT * FROM service_history",conn)
        return car,insurance,owners,sales,services
except Exception as e:
    raise e

try:
    def merging(car,insurance,owners,sales,services):
        merge1 = car.merge(insurance,left_on="Car_ID",right_on="Car_ID",how="inner")
        merge2 = merge1.merge(owners,right_on="Car_ID",left_on="Car_ID",how="inner")
        merge3 = merge2.merge(sales,right_on="Car_ID",left_on="Car_ID",how="inner")
        final = merge3.merge(services,right_on="Car_ID",left_on="Car_ID",how="inner")
        return final
except Exception as e:
    raise e


try:
    def preprocessing(final):
        final.columns = final.columns.str.lower()

        final.rename(columns={"purchase_year":"purchase_year_car","expiry_date":"expiry_date_insurance","provider":"insurance_provider"},inplace=True)

        final.drop(columns=["car_id","contact","owner_name","policy_number","buyer_name"],inplace=True)

        final["service_date"] = pd.to_datetime(final["service_date"])
        final["sale_date"] = pd.to_datetime(final["sale_date"])
        final["expiry_date_insurance"] = pd.to_datetime(final["expiry_date_insurance"])
        return final
except Exception as e:
    raise e


try:
    def database(name):
        mycursor.execute(text("CREATE DATABASE "+name))
        mycursor.commit()
except Exception as e:
    raise e

try:
    def to_sql(final):
        final.to_sql(name="cars",con=target1,if_exists="replace")

except Exception as e:
    raise e




def obj():
    car,insurance,owners,sales,services = read_data()
    final = merging(car,insurance,owners,sales,services)
    final = preprocessing(final)
    name = database(name="myyy")
    nn = to_sql(final)



if __name__ == "__main__":
    obj()

