from ...styles.colors import ColorEnum
from ...styles.typography import TypographyEnum

align_start = dict(
    align_items="start",
    width="100%",
)

details_text = dict(
    **TypographyEnum.HEADING_5_MEDIUM.value,
    padding="1em 0",
    color = ColorEnum.NEUTRAL_100.value,
    width="inherit",
)

progress_heading = dict(
    **TypographyEnum.PARAGRAPH_1_BOLD.value,
    padding="0.5em",
    color = ColorEnum.PURPLE_100.value,
    width="300px",
)

progress_bar = dict(
    box_sizing="border-box",
    border_radius="24px",
    background="transparent",
    border=f"2px solid {ColorEnum.PURPLE_500.value}",
    height="16px",
    padding="2px",
)

progress_text = dict(
    **TypographyEnum.PARAGRAPH_1_MEDIUM.value,
    color=ColorEnum.PURPLE_100.value,
)

progress_icon = dict(
    font_size="24px",
    border_radius="50%",
    _hover={
        "background_color": ColorEnum.NEUTRAL_400.value,
        "cursor": "pointer",
        },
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

heading_4 = dict(
    **TypographyEnum.HEADING_4_BOLD.value,
    **align_start
)

heading_5 = dict(
    **TypographyEnum.HEADING_5_BOLD.value,
    text_align="center",
    width="220px",
    overflow="hidden",
    text_overflow="ellipsis"
)

para_1 = dict(
    **TypographyEnum.PARAGRAPH_1_BOLD.value,
)

content_wrapper = dict(
    **align_start,
    gap="1em",
    padding="2em",
)

hr_wrapper = dict(
    display="flex",
    align_items="center",
    flex_wrap="nowrap",
    justify_content="space-between",
    width="inherit",
    padding="3em 2em"
)

pointer = dict(
    animation="upAndDown 0.5s infinite alternate",
)

planet_image = dict(
    width="120px",
    height="120px",
    cursor="pointer",
    transition="transform 0.3s",
    transition_timing_function="ease",
    z_index="2",
    _hover={"transform": "scale(1.1, 1.1)"},
)

planet_disabled = dict(
    **planet_image,
    filter="grayscale(100%)",
)

line = dict(
    position="absolute",
    z_index="1", 
    width="95%",
    padding_bottom="5em",
)


modal = dict(
    background_color = ColorEnum.NEUTRAL_500.value,
    min_width="auto",
    padding="4em",
    gap="2rem"
)

modal_content = dict(
    padding="0",
    width="inherit"
)

modal_heading = dict(
    **modal_content,
    **TypographyEnum.HEADING_1_MEDIUM.value,
)

modal_button = dict(
    **TypographyEnum.HEADING_6_MEDIUM.value,
    display="flex",
    border=f"1px solid {ColorEnum.NEUTRAL_300.value}",
    height="auto",
    box_sizing="border-box",
    padding="1.5em 1.5em",
    gap= "2em",
    border_radius="1em",
    width="47vw",
    color=ColorEnum.BLACK.value,
    background=ColorEnum.PURPLE_300.value,
)

modal_button_alt = dict(
    **TypographyEnum.HEADING_6_MEDIUM.value,
    display="flex",
    border=f"1px solid {ColorEnum.NEUTRAL_300.value}",
    height="auto",
    box_sizing="border-box",
    padding="1.5em 1.5em",
    gap= "2em",
    border_radius="1em",
    width="47vw",    
    color=ColorEnum.PURPLE_300.value,
    background="transparent",
)

block_wrapper_general = dict(
    height="auto",
    box_sizing="border-box",
    padding="1em 1.25em",
    border_radius="8px",
)

button = dict(
    **TypographyEnum.HEADING_6_MEDIUM.value,
    **block_wrapper_general,
    color=ColorEnum.BLACK.value,
    background=ColorEnum.PURPLE_300.value,
)

button_alt = dict(
    **TypographyEnum.HEADING_6_MEDIUM.value,
    **block_wrapper_general,
    color=ColorEnum.PURPLE_300.value,
    background="transparent",
    border=f"1px solid {ColorEnum.PURPLE_300.value}",
    width="inherit"
)

divider = dict(
    border_color = ColorEnum.NEUTRAL_100.value
)

quizModal_block_wrapper = dict(
    height="auto",
    box_sizing="border-box",
    padding="1em 1.25em",
    border_radius="8px",
)

quizModal = dict(
    background_color = ColorEnum.NEUTRAL_500.value,
    min_width="auto",
    padding="4em",
    gap="2rem"
)

quizModal_content = dict(
    padding="0",
    width="inherit",
    text_align="center",
    justify_content = "center",
)

quizModal_heading = dict(
    **quizModal_content,
    **TypographyEnum.HEADING_1_MEDIUM.value,
)

quizModal_button = dict(
    **TypographyEnum.HEADING_6_MEDIUM.value,
    **quizModal_block_wrapper,
    color=ColorEnum.BLACK.value,
    background=ColorEnum.PURPLE_300.value,
)

quizModal_button_alt = dict(
    **TypographyEnum.HEADING_6_MEDIUM.value,
    **quizModal_block_wrapper,
    color=ColorEnum.PURPLE_300.value,
    background="transparent",
)

subheading = dict(
    **TypographyEnum.HEADING_5_MEDIUM.value,
    margin_left = "2px",
    padding_bottom = "1em",
)
           
main = dict(
    **TypographyEnum.HEADING_2_MEDIUM.value,
)

detail = dict(
    color=ColorEnum.NEUTRAL_300.value,
)

username = dict(
    **TypographyEnum.HEADING_3_MEDIUM.value,
    **detail,
)

email = dict(
    **TypographyEnum.HEADING_5_MEDIUM.value,
    **detail,
)


button = dict(
    **TypographyEnum.HEADING_6_MEDIUM.value,
    height="auto",
    box_sizing="border-box",
    padding="1em 1.25em",
    border_radius="8px",
    width="inherit",
    color=ColorEnum.BLACK.value,
    background=ColorEnum.PURPLE_300.value,
    
)

button_alt = dict(
    **TypographyEnum.HEADING_6_MEDIUM.value,
    height="auto",
    box_sizing="border-box",
    padding="1em 1.25em",
    border_radius="8px",
    width="inherit",
    color=ColorEnum.PURPLE_300.value,
    background="transparent",
    border=f"1px solid {ColorEnum.PURPLE_300.value}",
)

button_del = dict(
    **TypographyEnum.HEADING_6_MEDIUM.value,
    height="auto",
    box_sizing="border-box",
    padding="1em 1.25em",
    border_radius="8px",
    width="inherit",
    color=ColorEnum.ERROR_300.value,
    background="transparent",
    border=f"1px solid {ColorEnum.ERROR_300.value}",
)

line = dict(
    border_bottom=f"1px solid {ColorEnum.NEUTRAL_300.value}",
    width="680px",
)

form = dict(
    display="flex",
    justify_content="center",
    align_items="center",
    padding="4em",
    border_radius="24px",
    background=ColorEnum.NEUTRAL_600.value,
    border=f"1px solid {ColorEnum.NEUTRAL_400.value}"
)

class_img = dict(
    width="80px",
    border_radius="4px",
)

column_wrapper = dict(
    display="flex",
    width="100%",
    flex_wrap="wrap_content",
    gap="1em",
)

modal = dict(
    background_color = ColorEnum.NEUTRAL_500.value,
    min_width="auto",
    padding="4em",
    gap="2rem"
)

modal_content = dict(
    padding="0",
    width="inherit"
)

modal_heading = dict(
    **modal_content,
    **TypographyEnum.HEADING_1_MEDIUM.value,
)

modal_button = dict(
    **TypographyEnum.HEADING_6_MEDIUM.value,
    height="auto",
    box_sizing="border-box",
    padding="1em 1.25em",
    border_radius="8px",
    color=ColorEnum.BLACK.value,
    background=ColorEnum.PURPLE_300.value,
)

modal_button_alt = dict(
    **TypographyEnum.HEADING_6_MEDIUM.value,
    height="auto",
    box_sizing="border-box",
    padding="1em 1.25em",
    border_radius="8px",
    color=ColorEnum.PURPLE_300.value,
    background="transparent",
    border=f"1px solid {ColorEnum.PURPLE_300.value}",
)

label = dict(
    margin_bottom="8px"
)

input_field = dict(
    height="auto",
    box_sizing="border-box",
    padding="1em 1.25em",
    border_radius="8px",
)

error_input_field = dict(
    color=ColorEnum.ERROR_300.value,
    border_color=ColorEnum.ERROR_300.value,
)            

button_block = dict(
    **TypographyEnum.HEADING_6_MEDIUM.value,
    height="auto",
    box_sizing="border-box",
    padding="1em 1.25em",
    border_radius="8px",
    width="100%",
    color=ColorEnum.PURPLE_300.value,
    background="transparent",
    border=f"1px solid {ColorEnum.PURPLE_300.value}",
)
    
block_wrapper = dict(
    display="flex",
    background=ColorEnum.NEUTRAL_500.value,
    border=f"1px solid {ColorEnum.NEUTRAL_300.value}",
    height="auto",
    box_sizing="border-box",
    padding="1.5em 1.5em",
    gap= "1em",
    border_radius="1em",
    width="47vw",
)

input_field_gap = dict(
    display="flex",
    flex_direction="column",
    gap="1em",
)