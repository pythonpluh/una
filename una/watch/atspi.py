# // modules
from .seen import Control, ControlType

# // constants
IMAGE = 27
LABEL = 29
PANEL = 39
LIST = 31
LIST_ITEM = 32
PASSWORD_TEXT = 40
PUSH_BUTTON = 43
SEPARATOR = 50
TOGGLE_BUTTON = 62
EDITBAR = 77
ENTRY = 79
DOCUMENT_FRAME = 82
HEADING = 83
LINK = 88
DOCUMENT_WEB = 95
LIST_BOX = 98
SECTION = 85
STATIC = 116
PUSH_BUTTON_MENU = 129
CONTROL_TYPES = {
    PUSH_BUTTON: ControlType.BUTTON,
    TOGGLE_BUTTON: ControlType.BUTTON,
    PUSH_BUTTON_MENU: ControlType.BUTTON,
    ENTRY: ControlType.EDIT,
    PASSWORD_TEXT: ControlType.EDIT,
    EDITBAR: ControlType.EDIT,
    LINK: ControlType.HYPERLINK,
    IMAGE: ControlType.IMAGE,
    LIST_ITEM: ControlType.LIST_ITEM,
    LIST: ControlType.LIST,
    LIST_BOX: ControlType.LIST,
    STATIC: ControlType.TEXT,
    LABEL: ControlType.TEXT,
    HEADING: ControlType.TEXT,
    DOCUMENT_WEB: ControlType.DOCUMENT,
    DOCUMENT_FRAME: ControlType.DOCUMENT,
    SEPARATOR: ControlType.SEPARATOR,
}
SHOWING = 25
FOCUSABLE = 11
WRAPPER_ROLES = (PANEL, SECTION)
PAGE_CLASSES = (
    "panels_",
    "accountPopoutButtonWrapper_",
    "nameTag_",
    "tileChild_",
    "avatarWrapper_",
    "voiceUser_",
    "privateChannels_",
    "rtcConnectionStatus",
    "clickablePing_",
    "connection_",
    "title_",
    "titleWrapper_",
    "guildDropdown_",
    "name_",
    "membersWrap_",
    "divider_",
    "message_",
    "systemMessage",
    "header_",
)

# // functions


def _has_state(states: list[int], state: int) -> bool:
    return len(states) > state // 32 and states[state // 32] & 1 << state % 32 != 0


# // api


def control(
    role: int, name: str, attributes: dict[str, str], states: list[int], link: str, children: tuple[Control, ...]
) -> Control:
    control_type = CONTROL_TYPES.get(role, ControlType.GROUP)
    if control_type == ControlType.TEXT and not name:
        name = "".join(child.name for child in children if child.type == ControlType.TEXT)

    aria_roles = attributes.get("xml-roles", "").split()
    aria_role = (
        aria_roles[0]
        if aria_roles
        else "time"
        if attributes.get("tag") == "time"
        else "heading"
        if role == HEADING
        else ""
    )

    return Control(
        type=control_type,
        classes=tuple(attributes.get("class", "").split()),
        automation_id=attributes.get("id", ""),
        role=aria_role,
        name=name,
        value=link,
        offscreen=not _has_state(states, SHOWING),
        children=children,
    )


def controls(
    role: int, name: str, attributes: dict[str, str], states: list[int], link: str, children: tuple[Control, ...]
) -> tuple[Control, ...]:
    wrapper = role in WRAPPER_ROLES and not name and not attributes.get("id") and not attributes.get("xml-roles")
    classes = attributes.get("class", "").split()
    if wrapper and not _has_state(states, FOCUSABLE) and not any(found.startswith(PAGE_CLASSES) for found in classes):
        return children

    return (control(role, name, attributes, states, link, children),)
