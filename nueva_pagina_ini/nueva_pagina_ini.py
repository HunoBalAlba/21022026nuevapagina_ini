# """Welcome to Reflex! This file outlines the steps to create a basic app."""

# import reflex as rx

# from rxconfig import config


# class State(rx.State):
#     """The app state."""


# def index() -> rx.Component:
#     # Welcome Page (Index)
#     return rx.container(
#         rx.color_mode.button(position="top-right"),
#         rx.vstack(
#             rx.heading("Welcome to Reflex!", size="9"),
#             rx.text(
#                 "Get started by editing ",
#                 rx.code(f"{config.app_name}/{config.app_name}.py"),
#                 size="5",
#             ),
#             rx.link(
#                 rx.button("Check out our docs!"),
#                 href="https://reflex.dev/docs/getting-started/introduction/",
#                 is_external=True,
#             ),
#             spacing="5",
#             justify="center",
#             min_height="85vh",
#         ),
#     )


# app = rx.App()
# app.add_page(index)


import reflex as rx
from nueva_pagina_ini.components.sidebar import sidebar
from nueva_pagina_ini.components.mobile_nav import mobile_nav
from nueva_pagina_ini.components.summary_cards import portfolio_summary
from nueva_pagina_ini.components.allocation_chart import allocation_chart
from nueva_pagina_ini.components.holdings_table import holdings_table
from nueva_pagina_ini.components.performers_widget import performers_widget
from nueva_pagina_ini.components.portfolio_modals import add_transaction_modal
from nueva_pagina_ini.components.goal_components import goals_summary_widget
from nueva_pagina_ini.states.dashboard_state import DashboardState
from nueva_pagina_ini.states.portfolio_state import PortfolioState
from nueva_pagina_ini.states.reports_state import ReportsState
from nueva_pagina_ini.pages.portfolio_page import portfolio_page
from nueva_pagina_ini.pages.watchlist_page import watchlist_page
from nueva_pagina_ini.pages.research_page import research_page
from nueva_pagina_ini.pages.reports_page import reports_page
from nueva_pagina_ini.pages.goals_page import goals_page

import reflex as rx

def dashboard_header() -> rx.Component:
    return rx.box(
        # Columna Izquierda (Títulos)
        rx.vstack(
            rx.heading(
                "Dashboard",
                size="8",  # Equivale a text-3xl
                color="gray.900",
                font_weight="bold",
                # tracking-tight no es un atributo directo, se omite o usa style
                style={"letter_spacing": "-0.025em"} 
            ),
            rx.vstack(
                rx.text(
                    "Welcome back, Alex. Here's your portfolio overview.",
                    font_weight="medium",
                    color="gray.500",
                ),
                rx.cond(
                    DashboardState.last_updated != "",
                    rx.text(
                        f"Last updated: {DashboardState.last_updated}",
                        size="1",  # text-xs
                        color="gray.400",
                        margin_top="0.25rem", # mt-1
                    ),
                ),
                align_items="flex_start",
                gap="0", # flex-col mt-1 (sin espacio extra si es solo un elemento)
            ),
            align_items="flex_start",
            width="100%",
        ),
        
        # Columna Derecha (Controles)
        rx.hstack(
            # Selector de Períodos
            rx.hstack(
                rx.foreach(
                    DashboardState.periods,
                    lambda period: rx.button(
                        period,
                        on_click=lambda: DashboardState.set_period(period),
                        size="1", # text-xs
                        font_weight="bold",
                        padding_x="1rem", # px-4
                        padding_y="0.375rem", # py-1.5
                        border_radius="lg", # rounded-lg
                        variant=rx.cond(
                            DashboardState.selected_period == period,
                            "solid",
                            "ghost"
                        ),
                        color_scheme="indigo", # Base color
                        # Simulación de estilos condicionales específicos
                        bg=rx.cond(
                            DashboardState.selected_period == period,
                            "white",
                            "transparent"
                        ),
                        color=rx.cond(
                            DashboardState.selected_period == period,
                            "#4f46e5", # indigo-600
                            "#6b7280" # gray-500
                        ),
                        border=rx.cond(
                            DashboardState.selected_period == period,
                            "1px solid #f3f4f6",
                            "transparent"
                        ),
                    ),
                ),
                bg="rgba(243, 244, 246, 0.8)", # gray-100/80
                border="1px solid #f3f4f6", # gray-100
                border_radius="0.75rem", # rounded-xl
                padding="0.375rem", # p-1.5
                gap="0.25rem", # gap-1
            ),

            # Botón Refresh
            rx.button(
                rx.hstack(
                    rx.cond(
                        DashboardState.is_loading,
                        rx.spinner(size="1", color="gray.500"),
                        rx.icon("refresh-cw", size=4, color="gray.500") # size 4 aprox 16px
                    ),
                    rx.text(
                        rx.cond(DashboardState.is_loading, "Updating...", "Refresh Prices"),
                        font_weight="bold",
                    ),
                    align="center",
                    gap="0.5rem",
                ),
                bg="white",
                border="1px solid #e5e7eb", # gray-200
                color="gray.700",
                padding_x="1rem", # px-4
                padding_y="0.625rem", # py-2.5
                border_radius="0.75rem", # rounded-xl
                font_weight="bold",
                variant="outline",
                disabled=DashboardState.is_loading,
            ),

            # Botón Add Transaction
            rx.button(
                rx.hstack(
                    rx.icon("plus", size=30, margin_right="0.5rem"), # size 5 aprox 18px
                    rx.text("Add Transaction"),
                    align="center",
                ),
                # Sustituimos el gradiente por un color solido indigo
                color_scheme="indigo",
                padding_x="1.25rem", # px-5
                padding_y="0.625rem", # py-2.5
                border_radius="0.75rem", # rounded-xl
                font_weight="bold",
                on_click=PortfolioState.toggle_add_transaction,
            ),
            
            gap="1rem", # gap-4
            align="center",
        ),
        
        # Contenedor Principal
        # Nota: Para replicar exactamente "flex-col md:flex-row" sin class_name, 
        # usaríamos un diccionario style para media queries, pero aquí usamos flex por defecto.
        display="flex",
        flex_direction="column", # Default móvil
        align_items="flex_start",
        justify_content="space_between",
        margin_bottom="2.5rem", # mb-10
        gap="1.5rem", # gap-6
        width="100%",
        # Hack para media query usando style si se requiere responsive exacto sin clases:
        style={"@media (min-width: 768px)": {"flex_direction": "row", "align_items": "center"}}
    )

def index() -> rx.Component:
    return rx.el.div(
        sidebar(current_page="Dashboard"),
        add_transaction_modal(),
        rx.el.main(
            mobile_nav(current_page="Dashboard"),
            rx.el.div(
                dashboard_header(),
                portfolio_summary(),
                rx.el.div(
                    rx.el.div(holdings_table(), class_name="lg:col-span-2"),
                    rx.el.div(
                        goals_summary_widget(),
                        allocation_chart(),
                        performers_widget(),
                        class_name="flex flex-col gap-8 lg:col-span-1",
                    ),
                    class_name="grid grid-cols-1 lg:grid-cols-3 gap-8 mt-8",
                ),
                class_name="max-w-[1600px] mx-auto w-full",
            ),
            class_name="flex-1 bg-[#F8FAFC] h-screen overflow-y-auto p-4 md:p-8 lg:p-10 scroll-smooth",
        ),
        class_name="flex w-full h-screen font-['Inter'] text-gray-900 antialiased selection:bg-indigo-100 selection:text-indigo-900 overflow-hidden",
    )


app = rx.App(
    theme=rx.theme(appearance="light"),
    stylesheets=[
        "https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap"
    ],
)
app.add_page(index, route="/", on_load=DashboardState.refresh_prices)
app.add_page(portfolio_page, route="/portfolios")
app.add_page(watchlist_page, route="/watchlist")
app.add_page(research_page, route="/research")
app.add_page(reports_page, route="/reports", on_load=ReportsState.on_mount)
app.add_page(goals_page, route="/goals")
from nueva_pagina_ini.pages.profile_page import profile_page
from nueva_pagina_ini.pages.notifications_page import notifications_page
from nueva_pagina_ini.pages.settings_page import settings_page

app.add_page(profile_page, route="/profile")
app.add_page(notifications_page, route="/notifications")
app.add_page(settings_page, route="/settings")
