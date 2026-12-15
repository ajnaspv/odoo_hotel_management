import {Interaction} from "@web/public/interaction";
import {registry} from "@web/core/registry";
import {rpc} from "@web/core/network/rpc";

export class DynamicSelect extends Interaction {
    static selector = ".s_dynamic_select";
    dynamicContent = {
        _root: {
            "t-att-class": () => ({
                "o_dynamic_select_loading": this.loading,
            }),
        },
    };

    setup() {

        this.select = this.el.querySelector("select");
        this.source = this.el.dataset.source;
        this.placeholder = this.el.dataset.placeholder;
        this.facilitySelect = document.querySelector('select[name="facility_select"]');
        this.roomTypeSelect = document.querySelector('select[name="room_type"]');
        // this.cache = new Map();
        this.requestId = 0;
        this.loading = false;
    }

     async willStart() {
        let options = [];
        try {
            options = await this.waitFor(
                rpc("/dynamic_select/options", {
                    facility_id: null,
                    room_type_id: null,
                })
            );
        } catch {
            options = [];
        }
        this.fillOptions(options);
    }

    start() {
        if (!this.facilitySelect) {
            return;
        }
        this.addListener(this.facilitySelect, "change", (ev) =>
            this.onFacilityChange(ev)
        );
        if (!this.roomTypeSelect) {
            return;
        }
        this.addListener(this.roomTypeSelect, "change", (ev) =>
            this.onRoomTypeChange(ev)
        );
        // The parent may already have a value, for example after a
        // validation error or when the browser restores the form.
        if (this.facilitySelect.value) {
            this.loadOptions(this.facilitySelect.value);
        }
    }

    onFacilityChange(ev) {
        let facilityId = ev.target.value;
        let roomTypeId;
        if (this.roomTypeSelect.value == ""){
           roomTypeId = null;
        }
        else{
            roomTypeId = this.roomTypeSelect.value;
        }
        if (!facilityId) {
            this.fillOptions([]);
            return;
        }
        this.loadOptions(facilityId,roomTypeId);
    }

    onRoomTypeChange(ev) {
        let roomTypeId = ev.target.value;
        let facilityId;
        if (this.facilitySelect.value == ""){
           facilityId = null;
        }
        else{
            facilityId = this.facilitySelect.value;
        }
        if (!roomTypeId) {
            this.fillOptions([]);
            return;
        }
        this.loadOptions(facilityId,roomTypeId);
    }

    async loadOptions(facilityId,roomTypeId) {
        const currentRequest = ++this.requestId;
        this.loading = true;
        this.updateContent();
        let options = [];
        try {
            options = await this.waitFor(
                rpc("/dynamic_select/options", {
                    facility_id: facilityId,
                    room_type_id: roomTypeId,
                })
            );
        } catch {
            options = [];
        }
        // Someone changed the parent again while we were waiting.
        // This response is stale, so we drop it.
        if (currentRequest !== this.requestId) {
            return;
        }
        // this.cache.set(facilityId, options);
        this.loading = false;
        this.updateContent();
        this.fillOptions(options);
    }

    fillOptions(options) {
        this.select.replaceChildren(new Option(this.placeholder, ""));
        for (const option of options) {
            this.select.append(new Option(option.label, option.id));
        }
    }
}

registry
    .category("public.interactions")
    .add("hotel_management.dynamic_select", DynamicSelect);
