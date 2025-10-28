select
    product_id,
    product_category_name,
    product_name_lenght,
    product_description_lenght,
    product_photos_qty,
    cast(product_weight_g as float64) as product_weight_g,
    cast(product_length_cm as float64) as product_length_cm,
    cast(product_height_cm as float64) as product_height_cm,
    cast(product_width_cm as float64) as product_width_cm
from {{ source('olist_raw', 'products') }}