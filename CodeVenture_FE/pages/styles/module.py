from ...styles.colors import ColorEnum
from ...styles.typography import TypographyEnum

align_start = dict(
    align_items="center",
    width="100%",
)

details_text = dict(
    **TypographyEnum.HEADING_5_MEDIUM.value,
    padding="1em 0",
    border_bottom=f"1px solid {ColorEnum.NEUTRAL_300.value}",
    color = ColorEnum.NEUTRAL_100.value,
    width="inherit",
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

subheading = dict(
    **TypographyEnum.HEADING_5_MEDIUM.value,
)

heading_color = dict(
    color=ColorEnum.PURPLE_300.value,
    **TypographyEnum.HEADING_1_BOLD.value
)

heading_4 = dict(
    **TypographyEnum.HEADING_4_BOLD.value,
)

heading_5 = dict(
    **TypographyEnum.HEADING_5_BOLD.value,
    text_align="center"
)

experience_text = dict(
    **TypographyEnum.HEADING_5_MEDIUM.value,
)

content_wrapper = dict(
    **align_start,
    gap="1em",
    padding="2em",
    z_index="2",
)

block_wrapper = dict(
    display="flex",
    background=ColorEnum.NEUTRAL_500.value,
    border=f"1px solid {ColorEnum.NEUTRAL_300.value}",
    box_sizing="border-box",
    padding="1.5em 1.5em",
    gap="2em",
    border_radius="1em",
    width="20vw",
    align_items="start",
)

modal_block_wrapper = dict(
    height="auto",
    box_sizing="border-box",
    padding="1em 1.25em",
    border_radius="8px",
)

button = dict(
    **TypographyEnum.HEADING_6_MEDIUM.value,
    **modal_block_wrapper,
    width="inherit",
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

modal = dict(
    background_color = ColorEnum.NEUTRAL_500.value,
    min_width="auto",
    padding="4em",
    gap="2rem"
)

modal_content = dict(
    padding="0",
    width="inherit",
    text_align="center",
    justify_content = "center",
)

modal_heading = dict(
    **modal_content,
    **TypographyEnum.HEADING_1_MEDIUM.value,
)

modal_text = dict(
    **TypographyEnum.HEADING_5_MEDIUM.value,
)

modal_button = dict(
    **TypographyEnum.HEADING_6_MEDIUM.value,
    **modal_block_wrapper,
    color=ColorEnum.BLACK.value,
    background=ColorEnum.PURPLE_300.value,
)

modal_button_alt = dict(
    **TypographyEnum.HEADING_6_MEDIUM.value,
    **modal_block_wrapper,
    color=ColorEnum.PURPLE_300.value,
    background="transparent",
)

flag = dict(
    cursor = "pointer",
    _hover = {"animation" : "upAndDown 0.5s infinite alternate"},
)

disabled = dict(
    cursor = "not-allowed",
)

error_text = dict(
    **modal_text,
    color = ColorEnum.ERROR_300.value
)
            
completed_text = dict(
    **modal_text,
    color = ColorEnum.GREEN_300.value
)

progress_bar = dict(
    box_sizing="border-box",
    border_radius="24px",
    background="transparent",
    border=f"2px solid {ColorEnum.PURPLE_500.value}",
    height="16px",
    padding="2px",
)