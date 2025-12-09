from collections import Counter
from .stat_strategy import StatStrategy

class MembersPerYearStrategy(StatStrategy):
    def compute(self, members):
        years = [m.join_date.split("/")[-1] for m in members if m.join_date]
        return Counter(years)
