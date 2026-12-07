USE product_price_analysis;

INSERT IGNORE INTO stores (store_name, city)
VALUES
    ('Магазин А', 'Москва'),
    ('Магазин Б', 'Москва');

INSERT IGNORE INTO products (product_name, category, unit)
VALUES
    ('Молоко', 'Молочные продукты', '1 л'),
    ('Хлеб', 'Выпечка', '1 шт.'),
    ('Яйца', 'Яйца', '10 шт.'),
    ('Макароны', 'Бакалея', '450 г');

-- Удаляем старые демоданные
DELETE FROM price_observations
WHERE source = 'Демонстрационные данные';

INSERT INTO price_observations
    (product_id, store_id, price, observed_at, in_stock, source)
SELECT
    p.product_id,
    s.store_id,
    v.price,
    NOW(),
    TRUE,
    'Демонстрационные данные'
FROM (
    SELECT 'Молоко' AS product_name, '1 л' AS unit,
           'Магазин А' AS store_name, 'Москва' AS city, 89.00 AS price
    UNION ALL SELECT 'Молоко', '1 л', 'Магазин Б', 'Москва', 95.00
    UNION ALL SELECT 'Хлеб', '1 шт.', 'Магазин А', 'Москва', 54.00
    UNION ALL SELECT 'Хлеб', '1 шт.', 'Магазин Б', 'Москва', 49.00
    UNION ALL SELECT 'Яйца', '10 шт.', 'Магазин А', 'Москва', 109.00
    UNION ALL SELECT 'Яйца', '10 шт.', 'Магазин Б', 'Москва', 115.00
    UNION ALL SELECT 'Макароны', '450 г', 'Магазин А', 'Москва', 79.00
    UNION ALL SELECT 'Макароны', '450 г', 'Магазин Б', 'Москва', 72.00
) AS v
JOIN products AS p
    ON p.product_name = v.product_name AND p.unit = v.unit
JOIN stores AS s
    ON s.store_name = v.store_name AND s.city = v.city;