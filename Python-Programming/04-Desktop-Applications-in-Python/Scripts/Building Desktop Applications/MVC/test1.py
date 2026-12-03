from records_app_tkinter import RecordStore
 
store = RecordStore("test_records.json")
store.add("Amina", "Pending")
store.add("John", "Confirmed")
 
print(len(store.records))                 # 2
print(store.search("jo"))                 # only John's record
print(RecordStore.validate("", "Pending"))  # Please enter a name.
