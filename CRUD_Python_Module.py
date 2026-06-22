from pymongo import MongoClient 
from bson.objectid import ObjectId 
# Import PyMongoError so database errors can be handled safely.
from pymongo.errors import PyMongoError

# Create the AnimalShelter class.
class AnimalShelter(object): 
    """ CRUD operations for Animal collection in MongoDB """ 

    # Initialize the MongoDB connection information.
    def __init__(self, username, password): 
        # Store the MongoDB host address.
        HOST = 'localhost'

        # Store the MongoDB port number.
        PORT = 27017

        # Store the database name.
        DB = 'aac'

        # Store the collection name.
        COL = 'animals'

        # Create the MongoDB client connection using the dashboard login values.
        self.client = MongoClient(
            'mongodb://%s:%s@%s:%d' % (username, password, HOST, PORT)
        )

        # Access the database.
        self.database = self.client[DB]

        # Access the collection.
        self.collection = self.database[COL]

    # Create method to implement the C in CRUD.
    def create(self, data):
        # Check that data exists before inserting
        if data is not None: 
            try:
                # Insert the document into MongoDB.
                self.collection.insert_one(data)
                # Return True if successful.
                return True
            # Handle database errors safely.
            except PyMongoError as e:
                # Print the error message.
                print("Create error:", e)
                # Return False if the insert fails.
                return False
        else:
            # Return False if no data was provided.
            return False
        
    # Read method to implement the R in CRUD.
    def read(self, query):
        try:
            # Use find() to search the collection.
            cursor = self.collection.find(query)
            # Convert the cursor to a list and return it.
            return list(cursor)
        except PyMongoError as e:
            # Print the error message.
            print("Read error:", e)
            # Return an empty list if the query fails.
            return []

            # Update method to implement the U in CRUD.
    def update(self, query, new_values):
        # Try to update matching documents in the collection.
        try:
            # Use update_many so all matching records can be changed.
            result = self.collection.update_many(query, {"$set": new_values})

            # Return the number of documents that were modified.
            return result.modified_count

        # Handle MongoDB errors safely.
        except PyMongoError as e:
            # Print the error message if the update fails.
            print("Update error:", e)

            # Return 0 because no records were updated.
            return 0

    # Delete method to implement the D in CRUD.
    def delete(self, query):
        # Try to delete matching documents from the collection.
        try:
            # Use delete_many so all matching records can be removed.
            result = self.collection.delete_many(query)

            # Return the number of documents that were deleted.
            return result.deleted_count

        # Handle MongoDB errors safely.
        except PyMongoError as e:
            # Print the error message if the delete fails.
            print("Delete error:", e)

            # Return 0 because no records were deleted.
            return 0