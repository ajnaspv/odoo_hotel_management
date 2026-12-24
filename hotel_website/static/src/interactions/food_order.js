import {Interaction} from "@web/public/interaction";
import {registry} from "@web/core/registry";
import {rpc} from "@web/core/network/rpc";

export class HotelFoodOrderInteraction extends Interaction {
    static selector = ".food_order_page";
    dynamicContent = {
        ".add-to-cart-btn": {
            "t-on-click": (ev) => this.addToCart(ev)
        },
         ".place-order-btn": {
            "t-on-click": (ev) => this.createOrder(ev)
        },
    };

    setup() {
    }

    // async willStart() {
    //     // Load saved todos from localStorage (or server)
    //     const saved = localStorage.getItem("todos");
    //     if (saved) {
    //         this.todos = JSON.parse(saved);
    //     }
    // }
    // start() {
    //     this.renderTodos();
    // }
    addToCart(ev) {
        // console.log("ok")
        // console.log(this)
        const foodCard = ev.currentTarget.closest('.food-card')
        let food_name = foodCard.querySelector('.food-name').innerText
        let food_price = foodCard.querySelector('.food-price').innerText
        let food_id = foodCard.querySelector('#food_id').value
        let food_category = foodCard.querySelector('.food-category').innerText
        let food_path = foodCard.querySelector('.food-image')
        let food_qty =1;
        let food_image = food_path.querySelector('img').src
        console.log(food_name, food_price, food_category, food_image);


        const cart_page = document.querySelector('.cart-page')
        // foodCart.querySelector('.cart-item-name').innerText = food_name
        // foodCart.querySelector('.cart-item-price').innerText = '$'+food_price
        // foodCart.querySelector('.cart-item-category').innerText = food_category
        // foodCart.querySelector('.cart-item-image').src = food_image
        // foodCart.querySelector('.cart-item-category').value

        let TEMPLATE = `<div class="card rounded-3 mb-4 cart-each-card" id="${food_id}">
                                <div class="card-body p-4">
                                    <div class="row d-flex justify-content-between align-items-center">
                                        <div class="col-md-2 col-lg-2 col-xl-2">
                                            <img
                                                    src=${food_image}
                                                    class="img-fluid rounded-3 cart-item-image"/>
                                        </div>
                                        <div class="col-md-3 col-lg-3 col-xl-3">
                                            <p class="lead fw-normal mb-2 cart-item-name">${food_name}</p>
                                            <p>
                                                <span class="text-muted cart-item-category">${food_category}</span>
                                            </p>
                                        </div>
                                         <div class="col-md-3 col-lg-3 col-xl-2 d-flex">
<!--                                            <button data-mdb-button-init data-mdb-ripple-init class="btn btn-link px-2"-->
<!--                                              onclick="this.parentNode.querySelector('input[type=number]').stepDown()">-->
<!--                                              <i class="fas fa-minus"></i>-->
<!--                                            -</button>-->
                            
                                            <input id="form1" min="0" name="quantity" value=${food_qty} type="number"
                                              class="form-control form-control-sm cart-item-qty" />
                            
<!--                                            <button data-mdb-button-init data-mdb-ripple-init class="btn btn-link px-2"-->
<!--                                              onclick="this.parentNode.querySelector('input[type=number]').stepUp()">-->
<!--                                              <i class="fas fa-plus"></i>-->
<!--                                            +</button>-->
                                          </div>
                                        <div class="col-md-3 col-lg-2 col-xl-2 offset-lg-1">
                                            <h5 class="mb-0 cart-item-price">$ ${food_price}</h5>
                                        </div>
                                    </div>
                                </div>
                            </div>`;
        cart_page.innerHTML += TEMPLATE
        console.log(cart_page)
        const foodCart = document.querySelector('.cart-each-card');
        this.qty = foodCart.querySelector('.cart-item-qty')
        console.log(this.qty.value)
        // this.orderBtn = document.querySelector('.place-order-btn');
        this.addListener(this.qty, "change", (ev) =>
            this.onQtyChange(ev)
        );
    }
    onQtyChange(ev){
        console.log("change",this.qty.value)
    }

    createOrder(ev) {
        const cart_items = ev.currentTarget.closest('.food-cart')
        console.log(cart_items)
        console.log(cart_items.querySelector('.cart-item-name').innerText)
        // let data = {
        //         'check_in_date':this.checkInDate.value,
        //         'expected_days':this.expectedDate.value,
        //         'bed_type':this.roomType.value,
        //         'facility_ids':this.facility.value,
        //     };
        //     console.log(data)
        //     rpc("/website/hotelbooking/create", {
        //             data: data,
        //         })
        //     window.location.href = '/website/hotelbooking/success';
        console.log("Submitted")
    }

    // destroy() {
    //     this.saveTodos();
    // }
}

registry.category("public.interactions").add("hotel_website.food_order", HotelFoodOrderInteraction);
