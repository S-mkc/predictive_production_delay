frappe.listview_settings['Work Order'] = {
    get_indicator: function(doc) {
        if (doc.delay_risk === "High") {
            return [__("High Delay Risk"), "red", "delay_risk,=,High"];
        } else if (doc.delay_risk === "Medium") {
            return [__("Medium Delay Risk"), "orange", "delay_risk,=,Medium"];
        } else if (doc.delay_risk === "Low") {
            return [__("Low Delay Risk"), "green", "delay_risk,=,Low"];
        }
    }
};
