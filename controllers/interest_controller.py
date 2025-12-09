from storage.interests_storage import InterestStorage

class InterestController:
    def __init__(self, file_path):
        self.storage = InterestStorage(file_path)

    def load_interests(self):
        return self.storage.load_interests()

    def get_interests_for_member(self, member_id):
        interests = self.storage.load_interests()
        return [i for i in interests if str(i.member_id) == str(member_id)]
