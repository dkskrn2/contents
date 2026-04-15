function localize_page() {
    //Localize by replacing __MSG_***__ meta tags
    objects = document.getElementsByTagName('html');
    for (let j = 0; j < objects.length; j++) {
        obj = objects[j];
        valStrH = obj.innerHTML.toString();
        valNewH = translate_msg(valStrH);

        if(valNewH != valStrH) {
            obj.innerHTML = valNewH;
        }
    }
}

function translate_msg(html_string) {
    valNewH = html_string.replace(/__MSG_(\w+)__/g, function(match, v1) {
        return v1 ? chrome.i18n.getMessage(v1) : "";
    });
    return valNewH;
}

// function translate_msg(html_string) {
//     return new Promise((resolve, reject) => {
//         const valNewH = html_string.replace(/__MSG_(\w+)__/g, function(match, v1) {
//             return v1 ? chrome.i18n.getMessage(v1) : "";
//         });
//
//         resolve(valNewH);
//     });
// }

document.addEventListener('DOMContentLoaded', function() {
    localize_page();
});


