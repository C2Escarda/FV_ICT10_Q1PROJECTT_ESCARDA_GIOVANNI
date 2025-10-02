from pyscript import document

prices = {
    "MENUITEM1": 115,
    "MENUITEM2": 160,
    "MENUITEM3": 95,
    "MENUITEM4": 160,
    "MENUITEM5": 175,
}
names = {
    "MENUITEM1": "Pasteeccino",
    "MENUITEM2": "Cookies and Cream Frappé",
    "MENUITEM3": "Shiloh Coffee",
    "MENUITEM4": "Pastee Mocha Frappé",
    "MENUITEM5": "Skibs Special Frappé",
}

def submit_order(event=None):
    # Prevent default form submission
    if event:
        event.preventDefault()

    name = document.getElementById("NAME").value.strip()
    address = document.getElementById("ADDRESS").value.strip()
    phone = document.getElementById("PHONE").value.strip()

    # Check if all required fields are filled
    if not name or not address or not phone:
        document.getElementById("output").innerHTML = "<span style='color:red;'>Please fill in all required fields.</span>"
        return

    selected_items = []
    total = 0
    for item_id in prices:
        checkbox = document.getElementById(item_id)
        if checkbox.checked:
            selected_items.append(names[item_id])
            total += prices[item_id]

    items_str = ", ".join(selected_items) if selected_items else "None"

    message = f"""
    Greetings {name},<br>
    Delivering to {address}! We'll be calling {phone} shortly to confirm order arrival.<br>
    You have ordered: {items_str}<br>
    Total price: ₱{total}<br>
    Energize, Satisfy!
    """
    document.getElementById("output").innerHTML = message

# Attach the handler to the form submit event
document.getElementById("orderForm").addEventListener("submit", submit_order)