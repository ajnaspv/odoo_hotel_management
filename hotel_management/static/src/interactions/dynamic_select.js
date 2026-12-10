import { Interaction } from "@web/public/interaction";
import { registry } from "@web/core/registry";
import { rpc } from "@web/core/network/rpc";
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
        this.parentSelect = document.querySelector(this.el.dataset.parent);
        this.cache = new Map();
        this.requestId = 0;
        this.loading = false;
    }
    start() {
        if (!this.parentSelect) {
            return;
        }
        this.addListener(this.parentSelect, "change", (ev) =>
            this.onParentChange(ev)
        );
        // The parent may already have a value, for example after a
        // validation error or when the browser restores the form.
        if (this.parentSelect.value) {
            this.loadOptions(this.parentSelect.value);
        }
    }
    onParentChange(ev) {
        const parentId = ev.target.value;
        if (!parentId) {
            this.fillOptions([]);
            return;
        }
        this.loadOptions(parentId);
    }
    async loadOptions(parentId) {
        if (this.cache.has(parentId)) {
            this.fillOptions(this.cache.get(parentId));
            return;
        }
        const currentRequest = ++this.requestId;
        this.loading = true;
        this.updateContent();
        let options = [];
        try {
            options = await this.waitFor(
                rpc("/dynamic_select/options", {
                    source: this.source,
                    parent_id: parentId,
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
        this.cache.set(parentId, options);
        this.loading = false;
        this.updateContent();
        this.fillOptions(options);
    }
    fillOptions(options) {
        this.select.replaceChildren(new Option(this.placeholder, ""));
        for (const option of options) {
            this.select.append(new Option(option.label, option.id));
        }
        this.select.disabled = !options.length;
    }
}
registry
    .category("public.interactions")
    .add("hotel_management.dynamic_select", DynamicSelect);
