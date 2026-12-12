from __future__ import annotations

import datetime

from typing_extensions import assert_type

from vobject.base import Component, ContentLine, isTextValue
from vobject.icalendar import (
    OFFSET_RE,
    UTC_UNTIL_RE,
    VTIMEZONE_END_YEAR,
    VTIMEZONE_MAX_END_YEAR,
    VTIMEZONE_MIN_START_YEAR,
    VTIMEZONE_START_YEAR,
    VCalendar2_0,
    datetimeYears,
    localUntil,
    vtimezoneYears,
)
from vobject.linebuffer import LogicalLineBuffer
from vobject.vcard import Nickname, isBase64Encoding, splitComponents

assert_type(isTextValue(ContentLine("UID", {}, "value")), bool)

assert_type(OFFSET_RE.pattern, str)
assert_type(UTC_UNTIL_RE.pattern, str)
assert_type(VTIMEZONE_END_YEAR, int)
assert_type(VTIMEZONE_MAX_END_YEAR, int)
assert_type(VTIMEZONE_MIN_START_YEAR, int)
assert_type(VTIMEZONE_START_YEAR, int)
assert_type(datetimeYears(datetime.datetime.now()), list[int])
assert_type(vtimezoneYears([2000]), tuple[int, int])
assert_type(localUntil("UNTIL=20000101T000000Z", "+0100"), str)

logical_line = LogicalLineBuffer()
logical_line.write("text")
assert_type(logical_line.endswith("text"), bool)
assert_type(logical_line.getvalue(), str)
logical_line.drop_last_char()
assert_type(logical_line.length, int)
assert_type(logical_line.qp_marker_seen, bool)

assert_type(Nickname.name, str)
assert_type(isBase64Encoding("B"), bool)
assert_type(splitComponents("one;two"), list[str])


def use_transform_context(component: Component) -> None:
    with VCalendar2_0.transformContext(component):
        pass
