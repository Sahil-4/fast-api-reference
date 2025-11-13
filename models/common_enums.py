import enum

class StatusEnum(str, enum.Enum):
    active = "active"
    inactive = "inactive"

class GenderEnum(str, enum.Enum):
    male = "male"
    female = "female"

class NewsletterEnum(str, enum.Enum):
    yes = "yes"
    no = "no"
