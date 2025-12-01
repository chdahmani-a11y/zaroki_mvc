# storage/json_storage.py
import json
from models.member import Member

class JSONStorage:
    def __init__(self, file_path, encoding='utf-8'):
        self.file_path = file_path
        self.encoding = encoding

    def save_member(self, member: Member):
        data = []
        try:
            with open(self.file_path, "r", encoding=self.encoding) as f:
                data = json.load(f)
        except FileNotFoundError:
            data = []

        data.append(member.to_dict())
        with open(self.file_path, "w", encoding=self.encoding) as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def load_members(self):
        members = []
        try:
            with open(self.file_path, "r", encoding=self.encoding) as f:
                data = json.load(f)
                for item in data:
                    m = Member(
                        student_id=item.get("student_id",""),
                        family_name=item.get("family_name",""),
                        first_name=item.get("first_name",""),
                        email=item.get("email",""),
                        phone=item.get("phone",""),
                        address=item.get("address",""),
                        join_date=item.get("join_date",""),
                        subscription_status=item.get("subscription_status","pending"),
                        skills=(item.get("skills","") or "").split(";") if item.get("skills") else [],
                        interests=(item.get("interests","") or "").split(";") if item.get("interests") else [],
                    )
                    members.append(m)
        except FileNotFoundError:
            pass
        return members
