from patterns.factory_subscription import SubscriptionFactory

def demo_factory():
    s1 = SubscriptionFactory.create_subscription("donation", 5000)
    s2 = SubscriptionFactory.create_subscription("monthly", 300)
    s3 = SubscriptionFactory.create_subscription("annual", 3000)
    print(s1.summary())
    print(s2.summary())
    print(s3.summary())

if __name__ == "__main__":
    demo_factory()
