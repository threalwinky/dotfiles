from kitty.fast_data_types import truncate_point_for_length, wcswidth

WIDTH = 34


def draw_title(data):
    text = f"{data['index']}  {data['title']}"
    mark = wcswidth(data['bell_symbol'] + data['activity_symbol'])
    width = max(1, min(WIDTH, data['max_title_length'] - 2) - mark)
    if wcswidth(text) > width:
        text = text[:truncate_point_for_length(text, width - 1)] + '…'
    return text + ' ' * (width - wcswidth(text))
