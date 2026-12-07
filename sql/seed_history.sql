USE product_price_analysis;

-- Удаляем старые тестовые данные
DELETE FROM price_observations
WHERE source = 'Демонстрационная история';

-- Берём последнюю цену каждого товара в каждом магазине
INSERT INTO price_observations
    (product_id, store_id, price, observed_at, in_stock, source)
SELECT
    latest.product_id,
    latest.store_id,
    ROUND(latest.price * periods.multiplier, 2),
    DATE_SUB(NOW(), INTERVAL periods.days_ago DAY),
    TRUE,
    'Демонстрационная история'
FROM (
    SELECT
        product_id,
        store_id,
        price,
        ROW_NUMBER() OVER (
            PARTITION BY product_id, store_id
            ORDER BY observed_at DESC, observation_id DESC
        ) AS row_num
    FROM price_observations
    WHERE source IS NULL OR source <> 'Демонстрационная история'
) AS latest
CROSS JOIN (
    SELECT 14 AS days_ago, 1.08 AS multiplier
    UNION ALL SELECT 7, 1.04
    UNION ALL SELECT 3, 1.02
) AS periods
WHERE latest.row_num = 1;