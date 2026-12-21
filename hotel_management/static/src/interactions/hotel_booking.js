import {Interaction} from "@web/public/interaction";
import {registry} from "@web/core/registry";
import {rpc} from "@web/core/network/rpc";

export class HotelBookingInteraction extends Interaction {
    static selector = ".booking-form";
    dynamicContent = {
    ".booking-confirm-btn": {
        "t-on-click": () => this.createBooking()
    },
};
    setup() {
        this.roomType = document.querySelector('select[name="room_type"]');
        this.facility = document.querySelector('select[name="facility_select"]');
        this.checkInDate = document.querySelector('input[name="check_in"]');
        this.expectedDate = document.querySelector('input[name="expected_days"]');
        this.errorMsg = document.querySelector('#error_msg');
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
        this.errorMsg.hidden = true;
        if (this.checkInDate.value == ""){
            this.errorMsg.hidden = false;
        }
        else{
            let data = {
                'check_in_date':this.checkInDate.value,
                'expected_days':this.expectedDate.value,
                'bed_type':this.roomType.value,
                'facility_ids':this.facility.value,
            };
            console.log(data)
            rpc("/website/hotelbooking/create", {
                    data: data,
                })
            window.location.href = '/website/hotelbooking/success';
        }
    }
    // destroy() {
    //     this.saveTodos();
    // }
}
registry.category("public.interactions").add("hotel_management.hotel_booking", HotelBookingInteraction);
