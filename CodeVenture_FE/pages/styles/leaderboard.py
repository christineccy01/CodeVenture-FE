from ...styles.colors import ColorEnum
from ...styles.typography import TypographyEnum

align_start = dict(
    align_items="start",
    width="100%",
)

content_wrapper = dict(
    **align_start,
    gap="1em",
    padding="2em",
)

heading_wrapper = dict(
    display="flex",
    justify_content="start",
    flex_wrap="wrap",
    width="80vw",
    margin_top="2em" 
)

heading_def = dict(
    **TypographyEnum.HEADING_1_BOLD.value,
)

heading_color = dict(
    color=ColorEnum.PURPLE_300.value,
    **TypographyEnum.HEADING_1_BOLD.value
)

subheading = dict(
    **TypographyEnum.HEADING_5_MEDIUM.value,
    margin_left = "2px",
    padding_bottom = "1em",
)

leaderboard = dict(
    **TypographyEnum.HEADING_5_MEDIUM.value,
    padding="1em 2em",
    background=ColorEnum.NEUTRAL_500.value,
    border=f"1px solid {ColorEnum.NEUTRAL_300.value}",
    border_radius="0.75em",
    width="80vw"
)

leaderboard_emp = dict(
    **TypographyEnum.HEADING_5_MEDIUM.value,
    color = ColorEnum.BLACK.value,
    padding="1em 2em",
    background=ColorEnum.PURPLE_300.value,
    border=f"1px solid {ColorEnum.BLACK.value}",
    border_radius="0.75em",
    width="80vw"
)