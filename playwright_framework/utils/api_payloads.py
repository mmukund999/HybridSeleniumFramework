from dataclasses import dataclass


@dataclass(frozen=True)
class UserPayload:
    name: str
    job: str


def build_user_payload() -> UserPayload:
    return UserPayload(name="Jordan", job="QA Engineer")
