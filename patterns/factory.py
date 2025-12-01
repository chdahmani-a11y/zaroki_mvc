# patterns/factory.py

from storage.csv_storage import CSVStorage

class StorageFactory:
    @staticmethod
    def create_storage(format, file_path):
        if format == "csv":
            return CSVStorage(file_path)

        elif format == "json":
            from storage.json_storage import JSONStorage
            return JSONStorage(file_path)

        else:
            raise ValueError("Format de stockage non supporté.")
