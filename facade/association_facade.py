from controllers.member_controller import MemberController
from controllers.statistics_controller import StatisticsController
from controllers.event_controller import EventController
from controllers.interest_controller import InterestController
from storage.csv_storage import CSVStorage

class AssociationFacade:

    def __init__(self):
        # storage
        self.member_storage = CSVStorage("data/association_data.csv")

        # controllers
        self.member_ctrl = MemberController("data/association_data.csv", None)
        self.stats_ctrl = StatisticsController("data/association_data.csv", "data/skills.csv")
        self.event_ctrl = EventController("data/events.csv")
        self.interest_ctrl = InterestController("data/interests.csv")

    # façade methods
    def get_all_members(self):
        return self.member_ctrl.load_members()

    def get_member_details(self, member_id):
        m = self.member_ctrl.get_member_by_id(member_id)
        events = self.event_ctrl.get_events_for_member(member_id)
        interests = self.interest_ctrl.get_interests_for_member(member_id)
        return m, events, interests

    def get_statistics(self):
        return self.stats_ctrl.get_summary()
