# // stdlib
from typing import Literal, NotRequired, TypedDict

# // types


class Answer(TypedDict):
    Text: str
    Response: str
    ReactionImage: str
    Result: str
    Effects: dict[str, int]
    Close: NotRequired[Literal["now", "later"]]
    Claim: NotRequired[Literal["sleep", "nobody", "only_you"]]
    BrushOff: NotRequired[bool]


class Question(TypedDict):
    Question: str
    Answers: list[Answer]


class GiftYes(TypedDict):
    Happy: str
    ReactionImage: str


class GiftNo(TypedDict):
    Text: str
    ReactionImage: str
    Happiness: NotRequired[int]
    Passion: NotRequired[int]
    Anger: NotRequired[int]
    Sadness: NotRequired[int]


class GiftCheat(TypedDict):
    Success: str
    SuccessReactionImage: str
    Fail: str
    FailReactionImage: str
    Happiness: NotRequired[int]
    Passion: NotRequired[int]
    Anger: NotRequired[int]
    Sadness: NotRequired[int]


class GiftResponses(TypedDict):
    Yes: GiftYes
    No: GiftNo
    Cheat: GiftCheat


class WatchQuestion(TypedDict):
    Question: str
    NameOnly: NotRequired[str]
    Fallback: NotRequired[str]
    Answers: list[Answer]


class MoodLines(TypedDict):
    Questions: list[WatchQuestion]
    Remarks: list[str]


class DeepQuestion(TypedDict):
    Intro: str
    Question: str
    NameOnly: NotRequired[str]
    Fallback: NotRequired[str]
    Answers: list[Answer]
