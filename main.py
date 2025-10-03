from pyscript import document, display

def ordercompute(e):  #customer info
    name = (document.getElementById("name").value)
    address = (document.getElementById("address").value)
    number = (document.getElementById("number").value)

    total = 0 #initializing total variable

    if document.getElementById("chicken").checked: #detects checked items and adds their price to total
        total = total + 210
    if document.getElementById("mami").checked:
        total = total + 110
    if document.getElementById("siopao").checked:
        total = total + 50
    if document.getElementById("siomai").checked:
        total = total + 50
    if document.getElementById("pork").checked:
        total = total + 150

    final_price = total + (total * 0.20) #adding 20% tax

    details = f'''Order for:\t {name}\r@ Address:\t {address}\rContact Number:\t {number}\rTotal\t ₱{final_price} (adjusted for tax)''' #order details in multiline string
    document.getElementById("output").innerText = details #shows the output