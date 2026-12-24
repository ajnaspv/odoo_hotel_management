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
        console.log(food_name,food_price,food_category,food_image);


        const cart_page = document.querySelector('.cart-page')
        const item = document.createElement("p");
          item.innerText = "This is a paragraph in a div element";
          item.style.width = "100px";
          item.style.height= "150px";
          item.style.backgroundColor = "lightblue";
          console.log(item)
        const foodCart = document.querySelector('.cart-each-card');
        foodCart.querySelector('.cart-item-name').innerText = food_name
        foodCart.querySelector('.cart-item-price').innerText = '$'+food_price
        foodCart.querySelector('.cart-item-category').innerText = food_category
        foodCart.querySelector('.cart-item-image').src = food_image

        console.log("qwertyui", cart_page)
        cart_page.appendChild(item)
    }
    // destroy() {
    //     this.saveTodos();
    // }
}
registry.category("public.interactions").add("hotel_website.food_order", HotelFoodOrderInteraction);
