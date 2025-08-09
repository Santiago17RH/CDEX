import flet as ft

def pantalla_inicio(page: ft.Page):

    return ft.View(
        route="/",
        controls=[
            ft.Column(
                controls=[
                    ft.Text(
                        "Bienvenido a CDEX",
                        size=28,
                        weight="bold",
                        text_align=ft.TextAlign.CENTER,
                        color=ft.Colors.BLUE_GREY_700
                    ),
                    ft.Container(height=30),
                    ft.ElevatedButton(
                        "Comenzar",
                        on_click=lambda _: page.go("/comparador"),
                        bgcolor=ft.Colors.BLUE,
                        color=ft.Colors.WHITE,
                        width=150,
                        height=45
                    ),
                    ft.TextButton(
                        "Más información",
                        on_click=lambda _: page.go("/informacion"),
                        width=150,
                        height=40
                    )
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=20
            )
        ],
        vertical_alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        bgcolor=ft.Colors.BLUE_GREY_50
    )
