import stripe
# Klucz ukryty dla bezpieczeństwa
stripe.api_key = "TU_WKLEJ_SWOJ_KLUCZ_PRYWATNIE"

def create_checkout_session(product):
    session = stripe.checkout.Session.create(
        payment_method_types=['card'],
        line_items=[{
            'price_data': {
                'currency': 'usd',
                'product_data': {'name': product.name},
                'unit_amount': int(product.price * 100), # centy
            },
            'quantity': 1,
        }],
        mode='payment',
        success_url='http://localhost:8000/api/products/', # wróć do listy po sukcesie
        cancel_url='http://localhost:8000/api/products/',
    )
    return session.url