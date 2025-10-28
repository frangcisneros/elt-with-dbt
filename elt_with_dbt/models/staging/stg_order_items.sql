select
    order_id,
    order_item_id,
    product_id,
    seller_id,
    cast(shipping_limit_date as timestamp) as shipping_limit_date,
    cast(price as float64) as price,
    cast(freight_value as float64) as freight_value
from {{ source('olist_raw', 'order_items') }}