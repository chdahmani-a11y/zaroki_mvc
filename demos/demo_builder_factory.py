import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from patterns.builder import MemberBuilder
from patterns.factory import StorageFactory

print("=== Member créé via Builder ===")

builder = (MemberBuilder()
           .set_student_id("999")
           .set_family_name("DAHMANI")
           .set_first_name("Chahira")
           .set_email("shahiradahmani@gmail.com")
           .set_phone("05525355")
           .set_address("Rue 150")
           .set_join_date("09/22/2020")
           .set_subscription("paid")
           .set_skills("Python;Flask")
)

member = builder.build()
print(member)
print(member.to_dict())

csv_store = StorageFactory.create_storage("csv", "data/demo_members.csv")
csv_store.save_members([member])

json_store = StorageFactory.create_storage("json", "data/demo_members.json")
json_store.save_member(member)

print("Member sauvegardé en data/demo_members.csv via CSVStorage")
print("Member sauvegardé en data/demo_members.json via JSONStorage")
