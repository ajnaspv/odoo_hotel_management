import {Interaction} from "@web/public/interaction";
import {registry} from "@web/core/registry";
import {rpc} from "@web/core/network/rpc";

export class HotelFoodOrderInteraction extends Interaction {
    static selector = ".food_order_page";
    dynamicContent = {
        ".add-to-cart-btn": {
            "t-on-click": (ev) => this.createBooking(ev)
        },
    };

    setup() {
        this.FoodName = document.querySelector('.card-title');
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
    createBooking(ev) {
        // console.log("ok")
        // console.log(this)
        const foodCard = ev.currentTarget.closest('.food-card')
        let food_name = foodCard.querySelector('.food-name').innerText
        let food_price = foodCard.querySelector('.food-price').innerText
        let food_category = foodCard.querySelector('.food-category').innerText
        let food_path = foodCard.querySelector('.food-image')
        let food_image = food_path.querySelector('img').src
        console.log(food_name, food_price, food_category, food_image);


        const cart_page = document.querySelector('.cart-page')
        // const foodCart = document.querySelector('.cart-each-card');
        // foodCart.querySelector('.cart-item-name').innerText = food_name
        // foodCart.querySelector('.cart-item-price').innerText = '$'+food_price
        // foodCart.querySelector('.cart-item-category').innerText = food_category
        // foodCart.querySelector('.cart-item-image').src = food_image

        let TEMPLATE = "<div class=\"card rounded-3 mb-4 cart-each-card\">\n" +
            "                                <div class=\"card-body p-4\">\n" +
            "                                    <div class=\"row d-flex justify-content-between align-items-center\">\n" +
            "                                        <div class=\"col-md-2 col-lg-2 col-xl-2\">\n" +
            "                                            <img\n" +
            "                                                    src=\"https://mdbcdn.b-cdn.net/img/Photos/new-templates/bootstrap-shopping-carts/img1.webp\"\n" +
            "                                                    class=\"img-fluid rounded-3 cart-item-image\"/>\n" +
            "                                        </div>\n" +
            "                                        <div class=\"col-md-3 col-lg-3 col-xl-3\">\n" +
            "                                            <p class=\"lead fw-normal mb-2 cart-item-name\">${food_name}</p>\n" +
            "                                            <p>\n" +
            "                                                <span class=\"text-muted cart-item-category\">Category</span>\n" +
            "                                            </p>\n" +
            "                                        </div>\n" +
            "                                        <div class=\"col-md-3 col-lg-2 col-xl-2 offset-lg-1\">\n" +
            "                                            <h5 class=\"mb-0 cart-item-price\">$499.00</h5>\n" +
            "                                        </div>\n" +
            "                                    </div>\n" +
            "                                </div>\n" +
            "                            </div>"
        cart_page.innerHTML += TEMPLATE
    }

    // destroy() {
    //     this.saveTodos();
    // }
}

registry.category("public.interactions").add("hotel_website.food_order", HotelFoodOrderInteraction);
