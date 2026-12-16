import {Interaction} from "@web/public/interaction";
import {registry} from "@web/core/registry";
import {rpc} from "@web/core/network/rpc";

export class HotelRooms extends Interaction {
    static selector = ".hotel_rooms";

    async willStart() {
        rpc('/get_hotel_rooms', {});
    }
}
registry
    .category("public.interactions")
    .add("hotel_management.hotel_rooms", HotelRooms);
