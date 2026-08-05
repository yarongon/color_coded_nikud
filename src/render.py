import re
from typing import Dict
from config import get_nikud_colors

NIKUD_NAME_TO_CHAR = {
    "shva": "\u05B0",
    "hataf_segol": "\u05B1",
    "hataf_patah": "\u05B2",
    "hataf_kamatz": "\u05B3",
    "hiriq": "\u05B4",
    "tzere": "\u05B5",
    "segol": "\u05B6",
    "patah": "\u05B7",
    "kamatz": "\u05B8",
    "holam": "\u05B9",
    "holam_haser": "\u05BA",
    "qubutz": "\u05BB",
    # "shuruk": "\u05BC", # Same as dagesh, but contextually a vowel
    "dagesh": "\u05BC",
    "meteg": "\u05BD",
    "maqaf": "\u05BE",
    "rafe": "\u05BF",
    "paseq": "\u05C0",
    "shin_dot": "\u05C1",
    "sin_dot": "\u05C2",
    "sofqpasuq": "\u05C3",
    "kamatz_katan": "\u05C7",
}

# Unicode for Vav
VAV = "\u05D5"
YOD = "\u05D9"
DAGESH_SHURUK = "\u05BC"

def get_char_to_color_map() -> Dict[str, str]:
    """Maps loaded configurations onto exact Unicode characters."""
    colors_config = get_nikud_colors()
    char_map = {}
    for name, color in colors_config.items():
        if name in NIKUD_NAME_TO_CHAR:
            char_map[NIKUD_NAME_TO_CHAR[name]] = color
        # Special handling for shuruk, as it shares a character with dagesh
        if name == "shuruk":
            char_map["shuruk"] = color
        if name == "tzere_before_yod":
            char_map["tzere_before_yod"] = color
        elif len(name) == 1 and "\u0591" <= name <= "\u05C7":
            char_map[name] = color
    return char_map

# Regex matching Hebrew combining marks (Te'amim, Nikud)
# Excludes spacing characters like Maqaf (\u05BE), Paseq (\u05C0), Sof Pasuq (\u05C3), Nun Hafukha (\u05C6)
COMBINING_MARKS_RE = re.compile(r'[\u0591-\u05BD\u05BF\u05C1-\u05C2\u05C4-\u05C5\u05C7]')

def process_word_html(word: str, char_to_color: Dict[str, str], base_text_color: str = "inherit") -> str:
    consonants = COMBINING_MARKS_RE.sub('', word) # Te'amim, niqqud, etc.
    
    def get_color(char: str, index: int) -> str | None:
        if not COMBINING_MARKS_RE.match(char):
            return None

        # Dagesh/Shuruk contextual coloring
        if char == DAGESH_SHURUK and "shuruk" in char_to_color:
            # It's a shuruk if it follows a Vav
            if index > 0 and word[index - 1] == VAV:
                return char_to_color["shuruk"]
            return None

        # Tzere contextual coloring
        if char == NIKUD_NAME_TO_CHAR["tzere"] and "tzere_before_yod" in char_to_color:
            # Check subsequent characters for a Yod before the next consonant
            next_char_index = index + 1
            while next_char_index < len(word) and COMBINING_MARKS_RE.match(word[next_char_index]):
                next_char_index += 1
            
            if next_char_index < len(word) and word[next_char_index] == YOD:
                return char_to_color["tzere_before_yod"]

        if char == "\u05B0":  # shva
            letters_before = len(re.findall(r'[\u05D0-\u05EA]', word[:index]))
            if letters_before > 1:
                return None
        return char_to_color.get(char)

    if word != "יְהוָה":
        word_colors = {get_color(char, i) for i, char in enumerate(word)}
        word_colors.discard(None)
    else:
        word_colors = None
                    
    if not word_colors:
        return f'<span class="nikud-word"><span style="color: {base_text_color};">{word}</span></span>'
        
    sorted_colors = sorted(list(word_colors))
    
    html_parts = ['<span class="nikud-word">']
    
    # Static base layer to dictate element bounding box dimensions securely
    html_parts.append(f'<span style="color: transparent;">{consonants}</span>')
    
    for i, current_color in enumerate(sorted_colors):
        allowed_colors = set(sorted_colors[i:])
        word_layer = ""
        for index, char in enumerate(word):
            if COMBINING_MARKS_RE.match(char):
                char_color = get_color(char, index)
                if char_color in allowed_colors or char_color is None:
                    word_layer += char
            else:
                word_layer += char
                
        html_parts.append(f'<span class="nikud-layer" style="color: {current_color};">{word_layer}</span>')

    # Top-most layer: paints consonants and uncolored nikud.
    # This layer is segmented to allow for special coloring, e.g., Vav with Shuruk/Cholam.
    vavs_to_colorize = {}  # Map from Vav index to color

    # Handle Shuruk
    shuruk_color = char_to_color.get("shuruk")
    if shuruk_color and shuruk_color in word_colors:
        for index, char in enumerate(word):
            if char == DAGESH_SHURUK and get_color(char, index) == shuruk_color:
                if index > 0 and word[index - 1] == VAV:
                    vavs_to_colorize[index - 1] = shuruk_color

    # Handle Cholam & Cholam Haser
    for nikud_name in ["holam", "holam_haser"]:
        nikud_char = NIKUD_NAME_TO_CHAR.get(nikud_name)
        nikud_color = char_to_color.get(nikud_char) if nikud_char else None
        if nikud_char and nikud_color and nikud_color in word_colors:
            for index, char in enumerate(word):
                if char == nikud_char:
                    if index > 0 and word[index - 1] == VAV:
                        vavs_to_colorize[index - 1] = nikud_color

    top_layer_parts = []
    current_segment = ""
    current_color = None

    for index, char in enumerate(word):
        char_to_add = None
        color_for_char = base_text_color

        if COMBINING_MARKS_RE.match(char):
            if get_color(char, index) is None:
                char_to_add = char
        else:  # Consonant
            char_to_add = char
            if index in vavs_to_colorize:
                color_for_char = vavs_to_colorize[index]
        
        if char_to_add:
            if current_color is None:
                current_color = color_for_char

            if color_for_char != current_color:
                if current_segment:
                    top_layer_parts.append(f'<span style="color: {current_color};">{current_segment}</span>')
                current_segment = char_to_add
                current_color = color_for_char
            else:
                current_segment += char_to_add
    
    if current_segment:
        top_layer_parts.append(f'<span style="color: {current_color};">{current_segment}</span>')

    html_parts.append(f'<span class="nikud-layer">{"".join(top_layer_parts)}</span>')
    html_parts.append('</span>')
    
    return "".join(html_parts)

def render_text(text: str, base_text_color: str = "inherit") -> str:
    char_to_color = get_char_to_color_map()
    
    # Isolate space structures (line-breaks, spaces) to prevent clipping layout issues
    tokens = re.findall(r'\S+|\s+', text)
    rendered_tokens = [token if token.isspace() else process_word_html(token, char_to_color, base_text_color) for token in tokens]
    return "".join(rendered_tokens)