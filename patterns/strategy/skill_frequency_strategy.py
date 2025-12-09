from collections import Counter
from .stat_strategy import StatStrategy

class SkillFrequencyStrategy(StatStrategy):
    def compute(self, members):
        skills = []
        for m in members:
            if m.skills:
                skills += m.skills.split(";")
        return Counter(skills)
