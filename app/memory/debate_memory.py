class DebateMemory:

    def __init__(self, topic):

        self.topic = topic

        # ==========================
        # System Status
        # ==========================
        self.currentSpeaker = "Moderator"
        self.currentAgent = "Research Agent"
        self.status = "Starting Debate"
        self.stage = "Research"
        self.progress = 0

        # Agent Tracking
        self.completed_agents = []
        self.logs = []

        # ==========================
        # Research
        # ==========================
        self.research = ""

        # ==========================
        # Moderator
        # ==========================
        self.moderator = ""

        # ==========================
        # Opening Statements
        # ==========================
        self.india = ""
        self.usa = ""
        self.china = ""

        # ==========================
        # Rebuttal Round
        # ==========================
        self.india_rebuttal = ""
        self.usa_rebuttal = ""
        self.china_rebuttal = ""

        # ==========================
        # Closing Statements
        # ==========================
        self.india_closing = ""
        self.usa_closing = ""
        self.china_closing = ""

        # ==========================
        # Judge
        # ==========================
        self.judge = ""

        # ==========================
        # Resolution
        # ==========================
        self.resolution = ""


    def get(self, key):
        return getattr(self, key, None)


    def set(self, key, value):
        setattr(self, key, value)


    def to_dict(self):

        return {

            "topic": self.topic,

            # ==========================
            # Live System Status
            # ==========================
            "currentSpeaker": self.currentSpeaker,
            "currentAgent": self.currentAgent,
            "status": self.status,
            "stage": self.stage,
            "progress": self.progress,

            "completed_agents": self.completed_agents,
            "logs": self.logs,

            # ==========================
            # Research
            # ==========================
            "research": self.research,

            # ==========================
            # Moderator
            # ==========================
            "moderator": self.moderator,

            # ==========================
            # Opening Statements
            # ==========================
            "india": self.india,
            "usa": self.usa,
            "china": self.china,

            # ==========================
            # Rebuttals
            # ==========================
            "india_rebuttal": self.india_rebuttal,
            "usa_rebuttal": self.usa_rebuttal,
            "china_rebuttal": self.china_rebuttal,

            # ==========================
            # Closing Statements
            # ==========================
            "india_closing": self.india_closing,
            "usa_closing": self.usa_closing,
            "china_closing": self.china_closing,

            # ==========================
            # Judge
            # ==========================
            "judge": self.judge,

            # ==========================
            # Resolution
            # ==========================
            "resolution": self.resolution
        }