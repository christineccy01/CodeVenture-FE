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

heading_color = dict(
    color=ColorEnum.WHITE.value,
    **TypographyEnum.HEADING_5_BOLD.value
)

heading_def = dict(
    **TypographyEnum.HEADING_2_BOLD.value,
    margin_left = "2px",
    padding_bottom = "1em",
)

heading_wrapper = dict(
    **heading_def,
    text_align="center",
    display="flex",
    justify_content="center",
    align_items = "center",
    width="100%",
    margin_top="2em",
)


subheading = dict(
    **TypographyEnum.HEADING_5_MEDIUM.value,
    margin_left = "2px",
    padding_bottom = "1em",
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
    **align_start,
    gap="1em",
    padding="2em",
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
    **TypographyEnum.HEADING_6_MEDIUM.value,
    **modal_block_wrapper,
    width="inherit",
    color=ColorEnum.PURPLE_300.value,
    background="transparent",
    border=f"1px solid {ColorEnum.PURPLE_300.value}",
)

box_wrapper = dict(
    **heading_def,
    text_align="center",
    display="flex",
    justify_content="center",
    align_items = "center",
    width="100%",
    height="100%",
    margin_top="2em" 
)

box_wrapper_alt = dict(
    display = "flex",
    justify_content="center",
    align_items="center",
    flex_direction = "column",
)

block_wrapper = dict(
    display="flex",
    box_sizing="border-box",
    padding="1.5em 1.5em",
    gap= "4em",
    border_radius="1em",
    width="100%",
    height="100vh",
    justify_content = "center",
    align_items="center",
)


