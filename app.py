from flask import Flask, render_template

app = Flask(__name__, static_folder='stat')

app.config['SEND_FILE_MAX_AGE_DEFAULT'] = 0

@app.after_request
def add_header(response):
    """Строгие заголовки против кэширования."""
    response.headers['Cache-Control'] = 'no-cache, no-store, must-revalidate, public, max-age=0'
    response.headers['Pragma'] = 'no-cache'
    response.headers['Expires'] = '0'
    return response

TEXT_COLOR = "#F0F8FF"
ROTATION_ANGLE = -90
BLUE_HEX_COLOR = '#3071b3'
SMALL_HEX_COLOR = "#4CAF50"

MAIN_SIDE = 50
MAIN_WIDTH = (3 ** 0.5) * MAIN_SIDE
MAIN_HALF_WIDTH = MAIN_WIDTH / 2

MAIN_HEX_POINTS = (
    f"0,{-MAIN_SIDE} "
    f"{MAIN_HALF_WIDTH},{-MAIN_SIDE / 2} "
    f"{MAIN_HALF_WIDTH},{MAIN_SIDE / 2} "
    f"0,{MAIN_SIDE} "
    f"{-MAIN_HALF_WIDTH},{MAIN_SIDE / 2} "
    f"{-MAIN_HALF_WIDTH},{-MAIN_SIDE / 2}"
)

SMALL_HEX_FACTOR = 0.25
SMALL_SIDE = MAIN_SIDE * SMALL_HEX_FACTOR
SMALL_HALF_WIDTH = (3 ** 0.5) * SMALL_SIDE / 2

SMALL_HEX_POINTS = (
    f"0,{-SMALL_SIDE} "
    f"{SMALL_HALF_WIDTH},{-SMALL_SIDE / 2} "
    f"{SMALL_HALF_WIDTH},{SMALL_SIDE / 2} "
    f"0,{SMALL_SIDE} "
    f"{-SMALL_HALF_WIDTH},{SMALL_SIDE / 2} "
    f"{-SMALL_HALF_WIDTH},{-SMALL_SIDE / 2}"
)


HEX_POSITIONS = [

    {'x': MAIN_HALF_WIDTH, 'y': MAIN_SIDE, 'color': BLUE_HEX_COLOR, 'code': 'e33Li3', 'name': 'Lithium',
     'info': 'Самый легкий щелочной металл.'},
    {'x': MAIN_HALF_WIDTH + MAIN_WIDTH, 'y': MAIN_SIDE, 'color': BLUE_HEX_COLOR, 'code': 'e29Ba56', 'name': 'Barium',
     'info': 'Мягкий щелочноземельный металл.'},
    {'x': MAIN_HALF_WIDTH + MAIN_HALF_WIDTH, 'y': MAIN_SIDE + 1.5 * MAIN_SIDE, 'color': BLUE_HEX_COLOR,
     'code': 'e12Fe26', 'name': 'Ferrum',
     'info': 'Самый распространенный металл на Земле.'},
]


ELEMENT_DETAILS = {
    'e33Li3': {
        'full_name': 'Литий (Lithium)',
        'description': 'Щелочной металл, используется в литиевых батареях и сплавах. Очень легкий.',
        'medical_use': 'Соли лития используются в психиатрии для стабилизации настроения при биполярном расстройстве (маниакально-депрессивном психозе).',
        'color': '#3071b3'
    },
    'e29Ba56': {
        'full_name': 'Барий (Barium)',
        'description': 'Мягкий щелочноземельный металл, быстро окисляется на воздухе.',
        'medical_use': 'Сульфат бария (BaSO4) используется в качестве рентгеноконтрастного средства для исследования желудочно-кишечного тракта ("бариевая каша").',
        'color': '#3071b3'
    },
    'e12Fe26': {
        'full_name': 'Железо (Ferrum)',
        'description': 'Самый распространенный металл, ключевой элемент в производстве стали.',
        'medical_use': 'Является незаменимым компонентом гемоглобина, используемого для лечения и профилактики анемии (малокровия).',
        'color': '#3071b3'
    }
}


ELEMENT_DETAILS = {
    'e33Li3': {
        'full_name': 'Литий (Lithium)',
        'description': 'Щелочной металл, используется в литиевых батареях и сплавах. Очень легкий.',
        'medical_use': 'Соли лития используются в психиатрии для стабилизации настроения при биполярном расстройстве (маниакально-депрессивном психозе).',
        'color': '#3071b3'
    },
    'e29Ba56': {
        'full_name': 'Барий (Barium)',
        'description': 'Мягкий щелочноземельный металл, быстро окисляется на воздухе.',
        'medical_use': 'Сульфат бария (BaSO4) используется в качестве рентгеноконтрастного средства для исследования желудочно-кишечного тракта ("бариевая каша").',
        'color': '#3071b3'
    },
    'e12Fe26': {
        'full_name': 'Железо (Ferrum)',
        'description': 'Самый распространенный металл, ключевой элемент в производстве стали.',
        'medical_use': 'Является незаменимым компонентом гемоглобина, используемого для лечения и профилактики анемии (малокровия).',
        'color': '#3071b3'
    }
}


@app.route('/')
def index():
    """Главная страница."""


    max_x = max(pos['x'] for pos in HEX_POSITIONS) + MAIN_HALF_WIDTH
    max_y = max(pos['y'] for pos in HEX_POSITIONS) + MAIN_SIDE

    padding = 20
    svg_width = max_x + MAIN_HALF_WIDTH + padding
    svg_height = max_y + MAIN_SIDE + padding

    return render_template(
        'index.html',
        HEX_POSITIONS=HEX_POSITIONS,
        MAIN_HEX_POINTS=MAIN_HEX_POINTS,
        SMALL_HEX_POINTS=SMALL_HEX_POINTS,
        ROTATION_ANGLE=ROTATION_ANGLE,
        TEXT_COLOR=TEXT_COLOR,
        MAIN_SIDE=MAIN_SIDE,
        SMALL_HEX_COLOR=SMALL_HEX_COLOR,
        svg_width=int(svg_width),
        svg_height=int(svg_height)
    )


@app.route('/element/<element_code>')
def element_page(element_code):
    """Отображает подробную информацию о выбранном элементе."""

    details = ELEMENT_DETAILS.get(element_code)


    if details is None:
        return render_template('error_404.html', message=f"Элемент с кодом {element_code} не найден."), 404


    return render_template(
        'element_details.html',
        details=details,
        element_code=element_code
    )

if __name__ == '__main__':
    app.run(debug=True)