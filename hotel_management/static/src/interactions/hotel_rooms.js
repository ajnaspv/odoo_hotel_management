import {Interaction} from "@web/public/interaction";
import {registry} from "@web/core/registry";
import {rpc} from "@web/core/network/rpc";
import {renderToElement} from "@web/core/utils/render";

export class HotelRooms extends Interaction {
    static selector = ".hotel_rooms";

    setup() {
        this.formContainer = document.querySelector(".hotel_rooms");
    }

    async willStart() {
        // let result = {}
        this.result = await this.waitFor(
            rpc("/get_hotel_rooms", {})
        )

    }
    start() {
        console.log(this.el)
        const room_page = renderToElement("hotel_management.hotel_rooms_list", {
            result:this.result,
        });
        console.log("sdfh", room_page)
        this.formContainer.replaceChildren(room_page)
    }
}


registry
    .category("public.interactions")
    .add("hotel_management.hotel_rooms", HotelRooms);
