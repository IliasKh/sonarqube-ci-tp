
def shipping_cost(subtotal, express=False):
    if subtotal < 0:
        raise ValueError("Montant négatif")

    if express:
        return 15.0

    if subtotal >= 100:
        return 0.0
    elif subtotal >= 50:
        return 5.0
    else:
        return 10.0


def loyalty_discount(subtotal, points):
    if subtotal < 0:
        raise ValueError("Montant négatif")

    if points < 0:
        raise ValueError("Points négatifs")

    if points >= 200:
        return subtotal * 0.15
    elif points >= 100:
        return subtotal * 0.10
    elif points >= 50:
        return subtotal * 0.05
    else:
        return 0.0


def final_amount(subtotal, points=0, express=False):
    # Calcul de la réduction et validation des points
    discount = loyalty_discount(subtotal, points)

    # Calcul des frais de livraison
    delivery = shipping_cost(subtotal, express)

    # Calcul du montant final
    total = subtotal - discount + delivery

    return round(total, 2)


def order_summary(subtotal, points=0, express=False):
    total = final_amount(subtotal, points, express)

    # Type de livraison
    delivery_label = "express" if express else "standard"

    # Catégorie de commande
    if total < 25:
        size_label = "petite"
    elif total < 100:
        size_label = "moyenne"
    else:
        size_label = "importante"

    return f"{size_label}: {delivery_label}, {total:.2f}"
