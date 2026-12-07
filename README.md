# Сравнение цен на продукты

Этот проект сравнивает стоимость небольшой продуктовой корзины в двух магазинах. Python загружает цены из MySQL, а Streamlit показывает их в таблицах и графиках.

Сейчас в базе только тестовые данные. Они нужны, чтобы проверить расчёты и работу дашборда; это не реальные цены и не данные о магазинах.

# Как устроены данные

В базе три таблицы:

- `products` — товары, категории и единицы измерения;
- `stores` — магазины и города;
- `price_observations` — цена товара в магазине, дата и наличие.

Дашборд показывает последнюю сохранённую цену для каждой пары «товар — магазин». Для графика истории в базу добавлены условные цены за предыдущие дни.

# Стек

Python, MySQL 8.4, pandas, SQLAlchemy, MySQL Connector/Python, python-dotenv и Streamlit.

# Запуск на macOS

Установи MySQL через Homebrew и запусти сервер:

```bash
brew install mysql@8.4
brew services start mysql@8.4
```

Из корневой папки проекта создай базу и таблицы:

```bash
$(brew --prefix mysql@8.4)/bin/mysql -u root < sql/schema.sql
```

Создай пользователя для приложения. Подключись к MySQL:

```bash
$(brew --prefix mysql@8.4)/bin/mysql -u root
```

В приглашении `mysql>` выполни команды, подставив свой локальный пароль вместо `YOUR_LOCAL_PASSWORD`:

```sql
CREATE USER 'price_app'@'localhost' IDENTIFIED BY 'YOUR_LOCAL_PASSWORD';
GRANT SELECT ON product_price_analysis.* TO 'price_app'@'localhost';
exit
```

Добавь тестовые цены:

```bash
$(brew --prefix mysql@8.4)/bin/mysql -u root < sql/seed.sql
$(brew --prefix mysql@8.4)/bin/mysql -u root < sql/seed_history.sql
```

Создай в корне проекта файл `.env` и заполни настройки подключения. Укажи тот же пароль, что и при создании пользователя:

```text
DB_HOST=127.0.0.1
DB_PORT=3306
DB_NAME=product_price_analysis
DB_USER=price_app
DB_PASSWORD=YOUR_LOCAL_PASSWORD
```

Не добавляй `.env` в репозиторий: он уже указан в `.gitignore`. Для GitHub можно создать `.env.example` с такими же настройками, но без настоящего пароля.

Создай виртуальное окружение и установи библиотеки:

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

Запусти дашборд:

```bash
streamlit run app.py
```

# Файлы проекта

```text
pet_price_analise/
├── app.py
├── requirements.txt
├── .gitignore
├── sql/
│   ├── schema.sql
│   ├── seed.sql
│   └── seed_history.sql
└── src/
    ├── config.py
    └── database.py
```

# Что можно улучшить

Следующий этап — заменить тестовые цены на данные с указанным источником и датой сбора. Затем можно добавить фильтры по периоду и городу, а также посмотреть, какие товары сильнее всего подорожали.