import {Interaction} from "@web/public/interaction";
import {registry} from "@web/core/registry";
import {rpc} from "@web/core/network/rpc";

export class HotelFoodOrderInteraction extends Interaction {
    static selector = ".food_items";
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
        console.log(ev.target)
    }
    // destroy() {
    //     this.saveTodos();
    // }
}
registry.category("public.interactions").add("hotel_website.food_order", HotelFoodOrderInteraction);
