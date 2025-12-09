from storage.events_storage import EventStorage

class EventController:
    def __init__(self, file_path):
        self.storage = EventStorage(file_path)

    def load_events(self):
        return self.storage.load_events()

    def get_events_for_member(self, member_id):
        events = self.storage.load_events()
        return [e for e in events if str(e.member_id) == str(member_id)]
