import reflex as rx

config = rx.Config(
    app_name="nueva_pagina_ini",
    plugins=[
        rx.plugins.SitemapPlugin(),
        rx.plugins.TailwindV4Plugin(),
    ]
)