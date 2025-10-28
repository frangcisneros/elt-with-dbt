with orders as (
    select * from {{ ref('stg_orders') }}
),
order_items as (
    select * from {{ ref('stg_order_items') }}
),
order_payments as (
    select * from {{ ref('stg_order_payments') }}
)

select
    -- Claves (Keys)
    o.order_id,
    o.customer_id,
    oi.product_id,
    oi.seller_id,

    -- Timestamps
    o.order_purchase_timestamp,
    o.order_delivered_customer_date,

    -- Métricas de Items
    oi.price,
    oi.freight_value,

    -- Métricas de Pagos
    op.payment_value,
    op.payment_installments,
    op.payment_type

from orders o

left join order_items oi
    on o.order_id = oi.order_id

left join order_payments op
    on o.order_id = op.order_id

where o.order_status = 'delivered' -- Opcional: filtrar solo pedidos completados