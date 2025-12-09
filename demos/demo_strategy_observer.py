from controllers.member_controller import MemberController
from views.console_view import ConsoleView

from patterns.strategy.paid_subscription_strategy import PaidSubscriptionStrategy
from patterns.strategy.skill_frequency_strategy import SkillFrequencyStrategy
from patterns.strategy.members_per_year_strategy import MembersPerYearStrategy

from patterns.observer.log_observer import LogObserver


controller = MemberController("data/association_data.csv", ConsoleView())
controller.add_observer(LogObserver())

members = controller.load_members()

print("\n=== STRATEGY TEST ===")
from controllers.statistics_controller import StatisticsController
sc = StatisticsController(members)

sc.set_strategy(PaidSubscriptionStrategy())
print("Paid members:", sc.compute())

sc.set_strategy(SkillFrequencyStrategy())
print("Skill frequencies:", sc.compute())

sc.set_strategy(MembersPerYearStrategy())
print("Members per year:", sc.compute())


print("\n=== OBSERVER TEST ===")
controller.add_member()   
controller.delete_member("1")
