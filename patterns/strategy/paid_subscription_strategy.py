from .stat_strategy import StatStrategy

class PaidSubscriptionStrategy(StatStrategy):
    def compute(self, members):
        return sum(1 for m in members if m.subscription_status.lower() == "paid")
