from ...styles.colors import ColorEnum
from ...styles.typography import TypographyEnum

align_start = dict(
    align_items="start",
    width="100%",
)

details_text = dict(
    **TypographyEnum.HEADING_5_MEDIUM.value,
    padding="1em 0",
    border_bottom=f"1px solid {ColorEnum.NEUTRAL_300.value}",
    color = ColorEnum.NEUTRAL_100.value,
    width="inherit",
)

heading_def = dict(
    **TypographyEnum.HEADING_2_BOLD.value,
    margin_left = "2px",
    padding_bottom = "1em",
)

subheading = dict(
    **TypographyEnum.HEADING_5_MEDIUM.value,
    margin_left = "2px",
    padding_bottom = "1em",
)

heading_color = dict(
    color=ColorEnum.WHITE.value,
    **TypographyEnum.HEADING_6_BOLD.value,
    max_height="20vh",
    overflow="scroll"
)

heading_4 = dict(
    **TypographyEnum.HEADING_4_BOLD.value,
)

heading_5 = dict(
    **TypographyEnum.HEADING_5_BOLD.value,
    text_align="center"
)

para_1 = dict(
    **TypographyEnum.PARAGRAPH_1_BOLD.value,
)

content_wrapper = dict(
    align_items="center",
    justify_content="center",
    gap="1em",
    padding="2em",
)

block_wrapper = dict(
    display="flex",
    box_sizing="border-box",
    padding="1.5em",
    gap="4em",
    border_radius="1em",
    width="80%",
    height="100vh",
    justify_content = "center",
    align_items="center",
)

modal_block_wrapper = dict(
    height="auto",
    box_sizing="border-box",
    padding="1em 1.25em",
    border_radius="8px",
)

button = dict(
    **modal_block_wrapper,
    **subheading,
    color=ColorEnum.BLACK.value,
    background=ColorEnum.PURPLE_300.value,
)

button_alt = dict(
    **modal_block_wrapper,
    **subheading,
    color=ColorEnum.PURPLE_300.value,
    background="transparent",
    border=f"1px solid {ColorEnum.PURPLE_300.value}",
)

hr_wrapper = dict(
    display="flex",
    align_items="center",
    flex_wrap="nowrap",
    justify_content="space-between",
    width="inherit",
)

pointer = dict(
    animation="upAndDown 0.5s infinite alternate",
)

box_wrapper = dict(
    **heading_def,
    text_align="center",
    display="flex",
    justify_content="center",
    align_items = "center",
    width="100%",
    height="100%",
    margin_top="2em",
    background=ColorEnum.NEUTRAL_300.value
)

box_wrapper_alt = dict(
    display = "flex",
    justify_content="center",
    align_items="center",
    flex_direction = "column",
    width="100%",
)

heading_wrapper = dict(
    **heading_def,
    color=ColorEnum.WHITE.value,
    text_align="center",
    display="flex",
    justify_content="center",
    align_items = "center",
    width="100%",
    margin_top="2em",
)

button_correct = dict(
    **modal_block_wrapper,
    **subheading,
    color=ColorEnum.BLACK.value,
    background=ColorEnum.GREEN_300.value,
)

button_wrong = dict(
    **modal_block_wrapper,
    **subheading,
    color=ColorEnum.BLACK.value,
    background=ColorEnum.RED.value,
)

example_text = dict(
    **TypographyEnum.HEADING_5_MEDIUM.value,
    padding="1em",
    background=ColorEnum.NEUTRAL_500.value,
    border=f"1px solid {ColorEnum.NEUTRAL_300.value}",
    border_radius="1em",
    width="inherit"
)

option_button = dict(
    **TypographyEnum.HEADING_5_MEDIUM.value,
    padding="1.5em",
    background=ColorEnum.NEUTRAL_500.value,
    border=f"1px solid {ColorEnum.NEUTRAL_300.value}",
    border_radius="1em",
    width="inherit"
)

option_button_selected = dict(
    **TypographyEnum.HEADING_5_MEDIUM.value,
    padding="1.5em",
    background=ColorEnum.GREEN_300.value,
    border=f"1px solid {ColorEnum.NEUTRAL_300.value}",
    border_radius="1em",
    width="inherit"
)