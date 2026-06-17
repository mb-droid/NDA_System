def class Platform:
    def __init__(self, name, family, milestone, report):
        self.name = name
        self.family = family
        self.milestone = milestone
        self.report = report

    def __str__(self):
        return f"{self.name} {self.family} {self.milestone}"
    
    def create_report(self, milestone):
        if not self.report:
            self.report = 123
        return
