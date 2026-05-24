import requests
from flask import Flask, redirect, render_template, request

app = Flask(__name__)

TELEGRAM_TOKEN = '8645678570:AAEbsQlTO2AYsMU7KuGuLgl3mo-iSLFIQw8'
CHAT_ID = '682028751'

# 1. Наше меню — это массив, состоящий из объектов (словарей)
MENU = [
    {
        "id": 1,
        "name": "Пепперони",
        "price": 590,
        "description": "Пикантные колбаски пепперони, много моцареллы и фирменный томатный соус.",
        "image": ""
    },
    {
        "id": 2,
        "name": "Маргарита",
        "price": 450,
        "description": "Классический вкус: свежие томаты, базилик, моцарелла и оливковое масло.",
        "image": ""
    },
    {
        "id": 3,
        "name": "4 Сыра",
        "price": 690,
        "description": "Сливочный соус, пармезан, чеддер, блю чиз и нежная моцарелла.",
        "image": ""
    },
    {
        "id": 4,
        "name": "Гавайская",
        "price": 620,
        "description": "Тропическая классика с сочной ветчиной, нежным куриным филе, сладкими ананасами и моцареллой.",
        "image": ""
    },
    {
        "id": 5,
        "name": "Мясное Ассорти",
        "price": 750,
        "description": "Сытный хардкор: бекон, охотничьи колбаски, ветчина, пепперони, соус барбекю и томаты.",
        "image": ""
    },
    {
        "id": 6,
        "name": "Грибная с трюфельным маслом",
        "price": 640,
        "description": "Ароматные шампиньоны, белые грибы, сливочный соус, моцарелла и капля изысканного трюфельного масла.",
        "image": ""
    },
    {
        "id": 7,
        "name": "Цыпленок Барбекю",
        "price": 610,
        "description": "Копченое куриное филе, пикантный соус BBQ, красный лук, бекон и много-много сыра.",
        "image": ""
    },
    {
        "id": 8,
        "name": "Дьявола (Очень острая)",
        "price": 630,
        "description": "Огненная пицца с острыми колбасками, перчиками халапеньо, перечным соусом и моцареллой.",
        "image": ""
    },
    {
        "id": 9,
        "name": "Морская с креветками",
        "price": 820,
        "description": "Тигровые креветки, нежный кальмар, сливочный соус, маслины и долька лимона для свежести.",
        "image": ""
    },
    {
        "id": 10,
        "name": "Вегетарианская",
        "price": 520,
        "description": "Легкий микс: болгарский перец, томаты, брокколи, кукуруза, шампиньоны и красный лук.",
        "image": ""
    },
    {
        "id": 11,
        "name": "Ветчина и Сыры",
        "price": 570,
        "description": "Просто и вкусно: нежная итальянская ветчина, сыр чеддер, пармезан и томатный соус.",
        "image": ""
    },
    {
        "id": 12,
        "name": "Греческая",
        "price": 590,
        "description": "Сыр фета, сочные томаты, огурцы, маслины, орегано и фирменный соус на оливковом масле.",
        "image": ""
    },
    {
        "id": 13,
        "name": "Чизбургер-пицца",
        "price": 680,
        "description": "Вкус любимого бургера: мясной фарш, маринованные огурчики, томаты, специальный бургер-соус и лук фри.",
        "image": ""
    },
    {
        "id": 14,
        "name": "Груша и Горгонзола",
        "price": 720,
        "description": "Изысканное сочетание сладкой груши, пикантного сыра с голубой плесенью, грецких орехов и меда.",
        "image": ""
    },
    {
        "id": 15,
        "name": "Карбонара",
        "price": 650,
        "description": "Бекон, сливочный соус, тертый пармезан, яичный желток, итальянские травы и чеснок.",
        "image": ""
    }
]

# 2. Наша корзина — пока это пустой массив (список)
CART = []

# Главная страница (Каталог)
@app.route("/")
def index():
    return render_template("index.html", pizzas=MENU)


# Страница корзины
@app.route("/checkout")
def checkout():
    total_price = 0
    for item in CART:
        total_price = total_price + item["price"]
    return render_template("checkout.html", cart=CART, total=total_price)


# Функция добавления в корзину
@app.route("/add-to-cart/<int:pizza_id>")
def add_to_cart(pizza_id):
    for pizza in MENU:
        if pizza["id"] == pizza_id:
            CART.append(pizza)
            break
    return redirect("/checkout")


# Функция очистки корзины
@app.route("/clear-cart")
def clear_cart():
    CART.clear()
    return redirect("/checkout")


# Страница с формой оформления заказа
@app.route('/order-form')
def order_form():
    if len(CART) == 0:
        return redirect('/checkout')
        
    total_price = 0
    for item in CART:
        total_price = total_price + item['price']
        
    return render_template('checkout_confirm.html', total=total_price)


# Обработчик отправки формы (когда нажали "Подтвердить заказ")
@app.route('/place-order', methods=['POST'])
def place_order():
    user_name = request.form.get('name')
    user_phone = request.form.get('phone')
    user_address = request.form.get('address')
    
    if CART: 
        # ФИКС: Создаем копию корзины, чтобы данные не стерлись до отправки
        cart_copy = CART.copy()
        send_telegram_order(user_name, user_phone, user_address, cart_copy)
    
    # Теперь спокойно очищаем оригинальную корзину
    CART.clear()
    
    return "<h1>Спасибо за заказ!</h1><p>Наш менеджер уже связывается с вами.</p><br><a href='/'>Вернуться в каталог</a>"


def send_telegram_order(user_name, user_phone, user_address, cart):
    pizzas_list = ", ".join([item['name'] for item in cart])
    total = sum(item['price'] for item in cart)
    
    text = (
        f"🍕 <b>Новый заказ!</b>\n\n"
        f"👤 <b>Имя:</b> {user_name}\n"
        f"📞 <b>Телефон:</b> {user_phone}\n"
        f"🏠 <b>Адрес:</b> {user_address}\n"
        f"🛒 <b>Пиццы:</b> {pizzas_list}\n"
        f"💰 <b>Сумма:</b> {total} руб."
    )
    
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    
    try:
        response = requests.post(url, data={"chat_id": CHAT_ID, "text": text, "parse_mode": "HTML"})
        if response.status_code != 200:
            print(f"🔴 Ошибка Telegram API: {response.status_code}")
            print(f"Детали ответа: {response.text}")
        else:
            print("🟢 Заказ успешно улетел в Telegram!")
    except Exception as e:
        print(f"🔴 Критическая ошибка при запросе: {e}")


if __name__ == "__main__":
    app.run(debug=True)