# home_db
# property [id,sqft,bhk,price,location,is_avilable,note]

from mysql import connector

class HomeListCreateRetrieveUpdateDelete:

    def __init__(self):
            
        try:
        
            self.connection = connector.connect(

                host = "localhost",
                user = "root",
                password = "Password@123",
                database = "home_db"
            )

            self.cursor = self.connection.cursor()

            print("database connected...")

        except Exception as e:
            print(e)

    def create(self,id=None,sqft=None,bhk=None,price=None,location=None,is_avilable=None,note=None):

        query = """
            INSERT INTO property (sqft,bhk,price,location,is_avilable,note) VALUES (%s,%s,%s,%s,%s,%s)
        """

        data=(sqft,bhk,price,location,is_avilable,note)

        self.cursor.execute(query,data)

        self.connection.commit()

        print("data inserted...")

    def list(self):

        query = "select * from property"

        self.cursor.execute(query)

        records = self.cursor.fetchall()

        if records:

            for row in records:

                print(row)

        else:

            print("No records exist...")

    def retrieve(self,id=None):

        query = "select * from property where id = %s"

        data = (id,)

        self.cursor.execute(query,data)

        record = self.cursor.fetchone()

        if record:

            print(record)

        else:

            print("No record to display...")

    def delete(self,id=None):

        query = "delete from property where id = %s"

        data = (id,)

        self.cursor.execute(query,data)

        self.connection.commit()

        print("record deleted...")

    def update(self,id=None,**kwargs):

        placeholder = ""

        for k in kwargs.keys():

            placeholder += k+"="+"%s"+","

        placeholder = placeholder.rstrip(",")

        query = f"UPDATE property SET {placeholder} where id = {id}"

        data = [v for v in kwargs.values()]

        self.cursor.execute(query,data)

        self.connection.commit()

        print("record updated...")
        

home_inst = HomeListCreateRetrieveUpdateDelete()
# home_inst.create(sqft=3000,bhk=4,price=75000000,location="Kuriachira",is_avilable=1,note="ready to stay")
home_inst.list()
# home_inst.retrieve(id=2)
# home_inst.delete(id=2)
# home_inst.update(id=2,sqft=5000,bhk=4)