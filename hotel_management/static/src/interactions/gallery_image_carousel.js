import {Interaction} from "@web/public/interaction";
import {registry} from "@web/core/registry";
import {rpc} from "@web/core/network/rpc";
import {renderToElement} from "@web/core/utils/render";

export class HotelGallery extends Interaction {
    static selector = ".hotel_gallery_images";

    setup() {
        this.pageContainer = document.querySelector(".hotel_gallery_images");
        const myCarouselElement = document.querySelector('#hotelGalleryImages')

    }

    async willStart() {
        this.result = await this.waitFor(
            rpc("/get_carousel_images", {})
        )
        console.log(this.result)
    }

    start() {
        const gallery_images = renderToElement("hotel_management.hotel_gallery_images", {
            result: this.result,
        });
        this.pageContainer.replaceChildren(gallery_images)
    }
}

registry
    .category("public.interactions")
    .add("hotel_management.gallery_image_carousel", HotelGallery);
