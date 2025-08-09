import flet as ft

def pantalla_informacion(page: ft.Page):

    def estilo_boton(boton):
        boton.style = ft.ButtonStyle(
            padding=20,
            bgcolor=ft.Colors.BLUE_GREY_50,
            overlay_color=ft.Colors.BLUE_50,
            color=ft.Colors.BLUE_GREY_900
        )
        return boton


    return ft.View(
        route="/informacion",
        scroll=ft.ScrollMode.AUTO,
        bgcolor=ft.Colors.BLUE_GREY_50,
        controls=[
            ft.Container(
                padding=ft.padding.all(50),
                expand=True,
                alignment=ft.alignment.center,
                content=ft.Column(
                    alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Container(
                            padding=30,
                            width=700,
                            bgcolor=ft.Colors.WHITE,
                            border_radius=16,
                            shadow=ft.BoxShadow(
                                blur_radius=12,
                                color=ft.Colors.BLUE_GREY_100,
                                offset=ft.Offset(2, 4)
                            ),
                            content=ft.Column(
                                spacing=20,
                                horizontal_alignment=ft.CrossAxisAlignment.START,
                                controls=[
                                    estilo_boton(ft.ElevatedButton(
                                            text="Volver al inicio",
                                            icon=ft.Icons.ARROW_BACK,
                                            on_click=lambda _: page.go("/")
                                    )),
                                    ft.Text("¿Cómo funciona este software?", size=26, weight="bold", text_align=ft.TextAlign.CENTER, color=ft.Colors.BLUE_GREY_700),
                                    ft.Text(
                                        "Este sistema permite analizar archivos Excel que contienen registros con fechas y valores (TOTALPEN).",
                                        size=16,
                                        text_align=ft.TextAlign.LEFT,
                                        color=ft.Colors.BLUE_GREY_600,
                                    ),
                                    ft.Text("Procesa automáticamente los valores por día o por turnos de 22:00 a 21:59.",
                                            size=15, text_align=ft.TextAlign.LEFT, color=ft.Colors.BLUE_GREY_700),
                                    ft.Text("Permite comparar esos valores con uno ingresado manualmente, mostrando si coinciden o cuánto difieren.",
                                            size=15, text_align=ft.TextAlign.LEFT, color=ft.Colors.BLUE_GREY_700),
                                    ft.Text("Interfaz simple y responsiva, ideal para análisis, auditorías o verificación de reportes de producción.",
                                            size=15, text_align=ft.TextAlign.LEFT, color=ft.Colors.BLUE_GREY_700),
                                    ft.Text("Puedes subir archivos Excel (.xls o .xlsx) ,se esperan mejoras futuras, tanto visuales como funciones.",
                                            size=15, text_align=ft.TextAlign.LEFT, color=ft.Colors.BLUE_GREY_700)
                                    
                                ]
                            )
                        )
                    ]
                )
            )
        ]
    )
