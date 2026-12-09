from enum import Enum

class AllureEpic(str, Enum):
    LMS = "LMC service"
    STUDENT = "Student service"
    ADMINISTRATION = "Administration service"