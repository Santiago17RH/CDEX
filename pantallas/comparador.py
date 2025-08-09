import flet as ft
import pandas as pd
from PIL import Image
from datetime import timedelta

def pantalla_excel_suma(page: ft.Page):

    archivo_excel = {"path": None, "name": None}
    archivo_pdf = {"path": None, "name": None}

    selected_excel = ft.Text("📄 Excel no seleccionado", color=ft.Colors.GREY_600)
    selected_pdf = ft.Text("📄 PDF no seleccionado", color=ft.Colors.GREY_600)
    resultado_suma = ft.Row([ft.Column(), ft.VerticalDivider(), ft.Column()], scroll=ft.ScrollMode.AUTO)
    resultado_comparacion = ft.Text("")
    mensaje_error = ft.Text("", color=ft.Colors.RED_600)

    total_excel = None
    
    # Crear un DatePicker y una variable para mostrar la fecha seleccionada
    def actualizar_fecha(e):
        fecha_mostrada.value = e.control.value.strftime("%d/%m/%Y")
        page.update()



    resultado_suma = ft.Row([
        ft.Column(), ft.VerticalDivider(),
        ft.Column(), ft.VerticalDivider(),
        ft.Column()
    ], scroll=ft.ScrollMode.AUTO)




    def estilo_textfield(textfield):
        textfield.border_radius = 12
        textfield.border_color = ft.Colors.BLUE_GREY_100
        textfield.content_padding = 15
        textfield.bgcolor = ft.Colors.WHITE
        textfield.expand = True
        return textfield
    

    def estilo_textfield1(textfield):
            textfield.border_radius = 12
            textfield.border_color = ft.Colors.BLUE_GREY_100
            textfield.content_padding = 23.5
            textfield.bgcolor = ft.Colors.WHITE
            textfield.expand = True
            return textfield



    
    def estilo_boton(boton):
        boton.style = ft.ButtonStyle(
            padding=20,
            bgcolor=ft.Colors.BLUE_GREY_50,
            overlay_color=ft.Colors.BLUE_50,
            color=ft.Colors.BLUE_GREY_900
        )
        return boton





    picker_fecha = ft.DatePicker(on_change=actualizar_fecha)
    fecha_mostrada = estilo_textfield(ft.TextField(
        label="📅 Fecha a consultar",
        hint_text="Ej: 01/01/2020",
    ))

    # Ícono clickeable con GestureDetector
    fecha_mostrada = estilo_textfield(ft.TextField(
        label="📅 Fecha a consultar",
        hint_text="Ej: 01/01/2020",
        suffix=ft.IconButton(
            icon=ft.Icons.CALENDAR_MONTH,
            icon_color=ft.Colors.BLUE_GREY_400,
            on_click=lambda _: setattr(picker_fecha, "open", True) or page.update()
        )
    ))

    fila_fecha = fecha_mostrada  # Ahora ya es un solo campo
    radio_comparacion = ft.RadioGroup(
    content=ft.Row([
        ft.Radio(
            value="fecha",
            label="📅 Comparar por (día natural)",
            label_style=ft.TextStyle(color=ft.Colors.BLUE_GREY_600)  # Color del texto
        ),
        ft.Radio(
            value="turno",
            label="🕙 Comparar por (22:00 - 21:59)",
            label_style=ft.TextStyle(color=ft.Colors.BLUE_GREY_600)
        ),
        ft.Radio(
            value="proceso",
            label="📁 Comparar F. PROCESO (Brinks)",
            label_style=ft.TextStyle(color=ft.Colors.BLUE_GREY_600)
        ),
    ]),
    value="proceso",
)
    def solo_numeros(e):
        # Reemplaza cualquier carácter que no sea un número
        e.control.value = ''.join(filter(str.isdigit, e.control.value))
        e.control.update()
    valor_objetivo_input = estilo_textfield1(ft.TextField(label="#️⃣ Valor a comparar", keyboard_type=ft.KeyboardType.NUMBER, on_change=solo_numeros))

    

    def on_excel_result(e: ft.FilePickerResultEvent):
        if e.files:
            archivo_excel["path"] = e.files[0].path
            archivo_excel["name"] = e.files[0].name
            selected_excel.value = f"📄 Excel: {archivo_excel['name']}"
            resultado_comparacion.value = ""
            resultado_suma.controls[0].controls.clear()
            resultado_suma.controls[2].controls.clear()
            mensaje_error.value = ""
            page.update()

    def on_pdf_result(e: ft.FilePickerResultEvent):
        if e.files:
            archivo_pdf["path"] = e.files[0].path
            archivo_pdf["name"] = e.files[0].name
            selected_pdf.value = f"📄 PDF: {archivo_pdf['name']}"
            resultado_comparacion.value = ""
            mensaje_error.value = ""
            page.update()

    def calcular_turno(dt):
        hora = dt.time()
        if hora >= pd.to_datetime("22:00").time():
            return (dt + timedelta(days=1)).date()
        else:
            return dt.date()

    def procesar_excel(e):
        nonlocal total_excel
        resultado_suma.controls[0].controls.clear()
        resultado_suma.controls[2].controls.clear()
        mensaje_error.value = ""
        if not archivo_excel["path"]:
            mensaje_error.value = "⚠️ Selecciona un archivo Excel."
            page.update()
            return

        try:
            df = pd.read_excel(archivo_excel["path"], sheet_name=0, header=8)
            df = df.dropna(how="all")

            if "FECHA" not in df.columns or "TOTALPEN" not in df.columns:
                mensaje_error.value = "⚠️ No se encontraron las columnas 'FECHA' o 'TOTALPEN'."
                page.update()
                return

            df["FECHA"] = pd.to_datetime(df["FECHA"], errors="coerce")
            df["TOTALPEN"] = pd.to_numeric(df["TOTALPEN"], errors="coerce")
            df = df.dropna(subset=["FECHA", "TOTALPEN"])

            df["FECHA_SOLO"] = df["FECHA"].dt.normalize()
            df["TURNO_10A10"] = df["FECHA"].apply(calcular_turno)

            df["F. PROCESO"] = pd.to_datetime(df["F. PROCESO"], errors="coerce")
            df["PROCESO_DIA"] = df["F. PROCESO"].dt.normalize()

            suma_proceso = df.groupby("PROCESO_DIA")["TOTALPEN"].sum().dropna()
            suma_por_fecha = df.groupby("FECHA_SOLO")["TOTALPEN"].sum().dropna()
            suma_turno = df.groupby("TURNO_10A10")["TOTALPEN"].sum().dropna()

            modo = radio_comparacion.value
            fecha_obj = fecha_mostrada.value.strip()
            fecha_obj_dt = pd.to_datetime(fecha_obj, errors="coerce") if fecha_obj else None

            resultado_suma.controls[0].controls.append(
                ft.Text("Total por día", weight="bold", size=16, color=ft.Colors.BLUE_GREY_700)
            )
            resultado_suma.controls[2].controls.append(
                ft.Text("Total por turno (22:00 a 21:59)", weight="bold", size=16, color=ft.Colors.BLUE_GREY_700)
            )

            resultado_suma.controls[4].controls.append(
                ft.Text("Total por F. PROCESO", weight="bold", size=16, color=ft.Colors.BLUE_GREY_700)
            )

            fechas = sorted(set(suma_por_fecha.index.date).union(suma_turno.index))
            for fecha in fechas:
                texto_normal = f"📅 {fecha.strftime('%d/%m/%Y')} → ${int(suma_por_fecha.get(pd.to_datetime(fecha), 0)):,}".replace(",", ".")
                inicio = (pd.to_datetime(fecha) - timedelta(days=1)).strftime("%d/%m/%Y 22:00:00")
                fin = pd.to_datetime(fecha).strftime("%d/%m/%Y 21:59:59")
                rango = f"{inicio} - {fin}"
                texto_turno = f"🕙 {rango} → ${int(suma_turno.get(fecha, 0)):,}".replace(",", ".")
                resultado_suma.controls[0].controls.append(ft.Text(texto_normal, color=ft.Colors.BLUE_GREY_700))
                resultado_suma.controls[2].controls.append(ft.Text(texto_turno, color=ft.Colors.BLUE_GREY_700))
                valor_proceso = int(suma_proceso.get(pd.to_datetime(fecha), 0))
                if valor_proceso == 0:
                    resultado_suma.controls[4].controls.append(ft.Text(f"📁 {fecha.strftime('%d/%m/%Y')} → -", color=ft.Colors.BLUE_GREY_700))
                else:
                    texto_proceso = f"📁 {fecha.strftime('%d/%m/%Y')} → ${int(suma_proceso.get(pd.to_datetime(fecha), 0)):,}".replace(",", ".")
                    resultado_suma.controls[4].controls.append(ft.Text(texto_proceso, color=ft.Colors.BLUE_GREY_700))

            if fecha_obj_dt:
                if modo:
                    total_excel = int(suma_turno.get(fecha_obj_dt.date(), 0))
                else:
                    total_excel = int(suma_por_fecha.get(fecha_obj_dt.normalize(), 0))

                if valor_objetivo_input.value:
                    try:
                        valor_objetivo = int(valor_objetivo_input.value)
                        if total_excel == valor_objetivo:
                            resultado_comparacion.value = f"✅ Coincide con el valor ingresado: ${total_excel:,}".replace(",", ".")
                            resultado_comparacion.color = ft.Colors.GREEN
                        if total_excel > valor_objetivo:
                            diferencia = abs(total_excel - valor_objetivo)
                            resultado_comparacion.value = f"⚠️ Diferencia con el valor ingresado faltan: ${diferencia:,}".replace(",", ".")
                            resultado_comparacion.color = ft.Colors.AMBER

                        if total_excel < valor_objetivo:
                            diferencia = abs(total_excel - valor_objetivo)
                            resultado_comparacion.value = f"⚠️ Diferencia con el valor ingresado sobran: ${diferencia:,}".replace(",", ".")
                            resultado_comparacion.color = ft.Colors.AMBER
                        
                            
                    except:
                        mensaje_error.value = "❌ El valor ingresado no es válido."

        except Exception as err:
            mensaje_error.value = f"❌ Error en Excel:\n{err}"

        page.update()


    def comparar_con_valor_manual(e):
        mensaje_error.value = ""
        resultado_comparacion.value = ""
        page.update()

        try:
            fecha_str = fecha_mostrada.value.strip()
            fecha_dt = pd.to_datetime(fecha_str, format="%d/%m/%Y", errors="coerce")

            if pd.isnull(fecha_dt):
                mensaje_error.value = "⚠️ Fecha inválida. Usa el formato DD/MM/YYYY."
                return

            modo = radio_comparacion.value
            valor_str = valor_objetivo_input.value.replace(".", "").replace(",", "")
            valor_objetivo = int(valor_str)

            df = pd.read_excel(archivo_excel["path"], sheet_name=0, header=8)
            df = df.dropna(how="all")
            df["FECHA"] = pd.to_datetime(df["FECHA"], errors="coerce")
            df["TOTALPEN"] = pd.to_numeric(df["TOTALPEN"], errors="coerce")
            df = df.dropna(subset=["FECHA", "TOTALPEN"])

            if modo == "turno":
                df["TURNO_10A10"] = df["FECHA"].apply(calcular_turno)
                total = int(df[df["TURNO_10A10"] == fecha_dt.date()]["TOTALPEN"].sum())
            elif modo == "proceso":
                df["F. PROCESO"] = pd.to_datetime(df["F. PROCESO"], errors="coerce")
                df["PROCESO_DIA"] = df["F. PROCESO"].dt.normalize()
                total = int(df[df["PROCESO_DIA"] == fecha_dt.normalize()]["TOTALPEN"].sum())
            else:
                df["FECHA_SOLO"] = df["FECHA"].dt.normalize()
                total = int(df[df["FECHA_SOLO"] == fecha_dt.normalize()]["TOTALPEN"].sum())

            if total == valor_objetivo:
                resultado_comparacion.value = f"✅ Coincide con el valor ingresado: ${total:,}".replace(",", ".")
                resultado_comparacion.color = ft.Colors.GREEN
            if total > valor_objetivo:
                diferencia = abs(total - valor_objetivo)
                resultado_comparacion.value = f"⚠️ Diferencia con el valor ingresado faltan: ${diferencia:,}".replace(",", ".")
                resultado_comparacion.color = ft.Colors.AMBER
            if total < valor_objetivo:
                diferencia = abs(total - valor_objetivo)
                resultado_comparacion.value = f"⚠️ Diferencia con el valor ingresado sobran: ${diferencia:,}".replace(",", ".")
                resultado_comparacion.color = ft.Colors.AMBER

        except Exception as err:
            mensaje_error.value = f"❌ Error al comparar:\n sube el documento exel primero o ingrese valores validos"   #Error al comparar:\n{err}

        page.update()

    picker_excel = ft.FilePicker(on_result=on_excel_result)
    picker_pdf = ft.FilePicker(on_result=on_pdf_result)
    page.overlay.extend([picker_excel, picker_pdf, picker_fecha])

    return ft.View(
    route="/sumar_excel",
    scroll=ft.ScrollMode.AUTO,
    controls=[
        ft.Container(
            expand=True,
            padding=ft.padding.all(50),
            alignment=ft.alignment.center,
            content=ft.Column(
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Container(
                        padding=50,
                        bgcolor=ft.Colors.WHITE,
                        border_radius=16,
                        
                        shadow=ft.BoxShadow(
                            blur_radius=12,
                            color=ft.Colors.BLUE_GREY_100,
                            offset=ft.Offset(2, 4)
                        ),
                        content=ft.Column(
                            spacing=20,
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[
                                ft.Row(
                                    controls=[
                                        estilo_boton(ft.ElevatedButton(
                                            text="Volver al inicio",
                                            icon=ft.Icons.ARROW_BACK,
                                            on_click=lambda _: page.go("/")
                                        ))
                                    ],
                                    alignment=ft.MainAxisAlignment.START 
                                ),  
                                ft.Text("Comparador de Excel", size=26, weight="bold", text_align=ft.TextAlign.CENTER, color=ft.Colors.BLUE_GREY_700),
                                ft.Text("Procesa tus archivos y verifica los valores diarios con facilidad.",
                                        size=16, color=ft.Colors.BLUE_GREY_600, text_align=ft.TextAlign.CENTER),

                                ft.Row(
                                    controls=[
                                        ft.Container(
                                            content=fila_fecha,
                                            padding=ft.padding.all(5),
                                            width=300
                                        ),
                                        ft.Container(
                                            content=valor_objetivo_input,
                                            padding=ft.padding.all(5),
                                            width=300
                                        )
                                    ],
                                    spacing=10,
                                    alignment=ft.MainAxisAlignment.CENTER,  # o SPACE_BETWEEN si quieres separación automática
                                    vertical_alignment=ft.CrossAxisAlignment.START,  # Para que estén alineados arriba
                                ),


                                
                                ft.Row(
                                    controls=[
                                        radio_comparacion
                                    ],
                                    alignment=ft.MainAxisAlignment.CENTER,
                                    vertical_alignment=ft.CrossAxisAlignment.CENTER
                                ),


                                ft.FilledButton(
                                    "Comparar valores ingresados",
                                    icon=ft.Icons.CHECK,
                                    on_click=comparar_con_valor_manual,
                                    bgcolor=ft.Colors.BLUE,
                                    color=ft.Colors.WHITE,
                                ),

                                resultado_comparacion,
                                mensaje_error,

                                estilo_boton(ft.ElevatedButton(
                                    "Seleccionar archivo Excel",
                                    icon=ft.Icons.UPLOAD_FILE,
                                    on_click=lambda _: picker_excel.pick_files(allowed_extensions=["xls", "xlsx"])
                                )),
                                selected_excel,

                                ft.FilledButton(
                                    "Procesar Excel",
                                    icon=ft.Icons.TABLE_CHART,
                                    bgcolor=ft.Colors.BLUE,
                                    color=ft.Colors.WHITE,
                                    on_click=procesar_excel
                                ),

                                resultado_suma,

                            ]
                        )
                    )
                ]
            )
        )
    ],
    bgcolor=ft.Colors.BLUE_GREY_50
)