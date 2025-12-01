# patterns/builder.py

class MemberBuilder:
    def __init__(self):
        self.data = {
            "student_id": "",
            "family_name": "",
            "first_name": "",
            "email": "",
            "phone": "",
            "address": "",
            "join_date": "",
            "subscription_status": "",
            "skills": "",
            "interests": ""
        }

    def set_student_id(self, sid): self.data["student_id"] = sid; return self
    def set_family_name(self, n): self.data["family_name"] = n; return self
    def set_first_name(self, p): self.data["first_name"] = p; return self
    def set_email(self, e): self.data["email"] = e; return self
    def set_phone(self, ph): self.data["phone"] = ph; return self
    def set_address(self, ad): self.data["address"] = ad; return self
    def set_join_date(self, jd): self.data["join_date"] = jd; return self
    def set_subscription(self, st): self.data["subscription_status"] = st; return self
    def set_skills(self, s): self.data["skills"] = s; return self

    def build(self):
        from models.member import Member
        return Member(**self.data)
