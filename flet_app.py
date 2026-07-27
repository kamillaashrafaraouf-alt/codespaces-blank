import flet as ft
import joblib

model = joblib.load("house_model.pkl")

def main(page: ft.Page):
    page.title = "Real Estate Agent Portal"

    beds = ft.TextField(label="Bedrooms")
    baths = ft.TextField(label="Bathrooms")
    sqft = ft.TextField(label="Square Feet")
    result = ft.Text(size=20)

    def predict_price(e):
        price = model.predict([[float(beds.value), float(baths.value), float(sqft.value)]])
        result.value = f"Estimated Price: ${price[0]:,.2f}"
        page.update()

    btn = ft.ElevatedButton("Calculate Valuation", on_click=predict_price)
    page.add(ft.Text("Agent Dashboard", size=30), beds, baths, sqft, btn, result)

ft.app(target=main, view=ft.WEB_BROWSER)