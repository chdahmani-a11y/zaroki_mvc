import pandas as pd
import matplotlib.pyplot as plt
import io

class StatisticsController:
    def __init__(self, members_file, skills_file=None):
        self.members_file = members_file
        self.skills_file = skills_file

    def get_summary(self):
        try:
            members_df = pd.read_csv(self.members_file, delimiter=';')
            total_members = len(members_df)

            subscription_stats = (
                members_df['subscription_status']
                .fillna('unknown')
                .str.lower()
                .value_counts()
            )

            top_skills = {}
            if self.skills_file:
                skills_df = pd.read_csv(self.skills_file, delimiter=';')
                top_skills = skills_df['skill_name'].value_counts().head(10)

            return {
                "total_members": total_members,
                "subscription_stats": subscription_stats,
                "top_skills": top_skills
            }

        except Exception:
            return {
                "total_members": 0,
                "subscription_stats": {},
                "top_skills": {}
            }

    def plot_subscriptions_bytes(self):
        try:
            members_df = pd.read_csv(self.members_file, delimiter=';')
            members_df['join_date'] = pd.to_datetime(members_df['join_date'], errors='coerce')

            paid_df = members_df[members_df['subscription_status'].str.lower() == 'paid']

            timeline = paid_df.groupby(paid_df['join_date'].dt.to_period('M')).size()

            plt.figure(figsize=(8,4))
            if not timeline.empty:
                timeline.index = timeline.index.to_timestamp()
                plt.plot(timeline.index, timeline.values, marker='o')
            else:
                plt.text(0.5, 0.5, "No data", ha="center")

            plt.tight_layout()

            buffer = io.BytesIO()
            plt.savefig(buffer, format="png")
            buffer.seek(0)
            plt.close()
            return buffer.getvalue()

        except Exception:
            # return empty image
            import PIL.Image
            img = PIL.Image.new("RGB", (500,250), "white")
            buf = io.BytesIO()
            img.save(buf, format="PNG")
            buf.seek(0)
            return buf.getvalue()
