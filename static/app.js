const params = new URLSearchParams(location.search);
const tableNo = params.get("table") || 1;
document.getElementById("table-number").value = tableNo;



fetch("/menu")
    .then(resp => resp.json())
    .then(dishes =>{
        const groups = {};
        for (const d of dishes) {
            if (!groups[d.category]) groups[d.category] = [];
            groups[d.category].push(d);
        }

        let html = "";                                                                                                                                  
        for (const category in groups){
            html += `<h2>${category}</h2>`;
            for (const d of groups[category]){
                html += `<p>${d.name} - ￥${d.price} 
                <button onclick="subFromCart(${d.id})">-</button>
                <span id="qty-${d.id}">0</span>
                <button onclick="addToCart(${d.id})">+</button>
                <input type="text" id="note-${d.id}" placeholder="备注">
                </p>`;               
            }
        }
        document.getElementById("menu").innerHTML = html;
    });

const cart = {};

function addToCart(dishId){
    cart[dishId] = (cart[dishId] || 0) + 1;
    updateQty(dishId);
    
}

function subFromCart(dishId){
    if(cart[dishId] > 0){
        cart[dishId] -= 1;
    }
    updateQty(dishId);
    
}

function updateQty(dishId){
    document.getElementById("qty-" + dishId).textContent = cart[dishId] || 0;
}

function submitOrder() {

    const items = [];
    for (const dishes in cart) {
        const qty = cart[dishes];
        if (qty > 0){
            const noteBox = document.getElementById("note-" + dishes);
            items.push({
                dish_id: Number(dishes),
                quantity: qty,
                note: noteBox ? noteBox.value : ""

            });            
        }
    }  
    if (items.length == 0){
        alert("您还没点菜哦");
        return;
    }
    const orderData = {
        table_number: Number(document.getElementById("table-number").value),
        is_packaged: document.getElementById("packaged").checked,
        items: items 
    };

    fetch("/orders", {
        method: "POST",
        headers: { "Content-Type": "application/json"},
        body: JSON.stringify(orderData)

    })
    .then(resp => resp.json())
    .then(data => {
        if (data.order_id !== undefined) {
            document.getElementById("menu").innerHTML =
                `<h2>🎉 下单成功！</h2>
                 <p>您的单号：<b>${data.order_id}</b>，合计 ￥${data.total_price}</p>
                 <p>请稍候，菜品马上来～</p>`;

        } else{
            alert("下单失败: " + data.detail)
        }     
    


    });   
}





