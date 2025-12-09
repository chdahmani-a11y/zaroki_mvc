from storage.csv_storage import CSVStorage
from patterns.observer.subject import Subject

class MemberController(Subject):
    def __init__(self, file_path, view):
        super().__init__()
        self.file_path = file_path
        self.storage = CSVStorage(file_path)
        self.view = view

    def load_members(self):
        return self.storage.load_members()

    def add_member(self):
        data = self.view.ask_new_member_data()
        members = self.storage.load_members()
        from models.member import Member
        members.append(Member(**data))
        self.storage.save_members(members)
        
        self.notify("🎉 Nouveau membre ajouté !")
        self.view.show_message("Ajouté avec succès.")

    def delete_member(self, student_id):
        members = self.storage.load_members()
        new_list = [m for m in members if m.student_id != student_id]
        if len(new_list) != len(members):
            self.storage.save_members(new_list)
            self.notify(f"❌ Membre {student_id} supprimé.")
            return True
        return False
