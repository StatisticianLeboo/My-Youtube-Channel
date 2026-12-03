import os
import json

DATA_FILE = "records.json"
STATUS_OPTIONS = ["Pending", "Confirmed", "Cancelled"]

class RecordStore:
    """Keeps a list of records and saves them to a JSON file."""
 
    def __init__(self, filename=DATA_FILE):
        self.filename = filename
        self.records = []          # a list of dictionaries
        self.next_id = 1           # every record gets its own unique id
        self.load()
 
    def load(self):
        """Read the records from the file, if the file exists."""
        if not os.path.exists(self.filename):
            return
        with open(self.filename, "r", encoding="utf-8") as f:
            data = json.load(f)
        self.records = data.get("records", [])
        self.next_id = data.get("next_id", 1)
 
    def save(self):
        """Write all records to the file."""
        data = {"next_id": self.next_id, "records": self.records}
        with open(self.filename, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
    @staticmethod
    def validate(name, status):
        """Return an error message if the input is invalid, else None."""
        if not name.strip():
            return "Please enter a name."
        if status not in STATUS_OPTIONS:
            return "Please choose a valid status."
        return None
 
    def add(self, name, status):
        record = {"id": self.next_id, "name": name.strip(), "status": status}
        self.next_id += 1
        self.records.append(record)
        self.save()
        return record
 
    def get(self, record_id):
        """Return the record with this id, or None."""
        for record in self.records:
            if record["id"] == record_id:
                return record
        return None
    def update(self, record_id, name, status):
        record = self.get(record_id)
        if record is None:
            return False
        record["name"] = name.strip()
        record["status"] = status
        self.save()
        return True
 
    def delete(self, record_id):
        before = len(self.records)
        # Build a NEW list without the record. Never remove items from a
        # list while you are looping over that same list.
        self.records = [r for r in self.records if r["id"] != record_id]
        if len(self.records) == before:
            return False
        self.save()
        return True
 
    def search(self, text):
        """Return the records whose name or status contains the text."""
        text = text.strip().lower()
        if not text:
            return list(self.records)
        return [
            r for r in self.records
            if text in r["name"].lower() or text in r["status"].lower()
        ]
