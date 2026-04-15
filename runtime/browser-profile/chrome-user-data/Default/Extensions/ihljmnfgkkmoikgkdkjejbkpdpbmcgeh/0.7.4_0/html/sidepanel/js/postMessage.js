// const PREVIEW_LENGTH = 500; // number characters to show in preview
const DEBUG_POSTMESSAGE = false;


function logMessage(...messages) {
    if (DEBUG_POSTMESSAGE) {
        console.log("[PostMessage]", ...messages);
    }
}


$(document).ready(function() {
    $("#panel-listly-run").click(function() {
        const message = {};


        // 모드에 따라 액션 이름 조정
        message.action = window.panelMode === 'tabspart' ? "listly-tabs-run" : "listly-run";


        message.extract = [];
        const selectors = document.querySelectorAll(".form-control");
        for (let i = 0; i < selectors.length; i++) {
            if (selectors[i].id.substring(0, 15) === "attribute_input") // ignore attribute input field
                continue;
            const id = selectors[i].id.substring(14);
            let selector_data = {};
            selector_data = get_preview_metadata(selector_data, id);
            selector_data.iframe_info = id in iframe_info ? iframe_info[id] : null;  //null -> window.top
            message.extract.push(selector_data);
        }
        // [{
        //     'selector': '.class',
        //     'type': 0...3,
        // }, ..., ]


        logMessage('[RUN] postMessage action to window.parent:', message.action);
        logMessage('[CHECK] message.extract:', message.extract);


        if (message.extract.length > 0)
            window.parent.postMessage(message, "*");
    });

    // Close Side Panel
    $("#panel-listly-close").click(function() {
        const message = {};
        message.action = "close-panel"; // "reset-selector";
        window.parent.postMessage(message, "*");
    });

    // Minimize / Maximize the height of side panel
    $("#panel-listly-collapse").click(function() {
        const message = {};
        if ($(this).attr('listly-parts-minimize') == 'false') {
            message.action = 'minimize-panel';
            $(this).attr('listly-parts-minimize', 'true');
            $('#min-icon').hide();
            $('#max-icon').show();
        } else {
            message.action = 'maximize-panel';
            $(this).attr('listly-parts-minimize', 'false');
            $('#max-icon').hide();
            $('#min-icon').show();
        }
        window.parent.postMessage(message, "*");
    });

    // Move side panel to the Left / Right
    $("#panel-listly-move-left").click(function() {
        const message = {};
        message.action = 'move-panel-left';
        window.parent.postMessage(message, "*");
    });
    $("#panel-listly-move-right").click(function() {
        const message = {};
        message.action = 'move-panel-right';
        window.parent.postMessage(message, "*");
    });

    window.addEventListener('message', receiveMessage, false);
});

let cnt = 1;
let iframe_info = {};
const options = [
    {
        value: "text",
        text: "Default",
    },
    {
        value: "text-integrated",
        text: "Plain Text",
    },
    {
        value: "attribute",
        text: "HTML Attribute",
    },
    {
        value: "raw-html",
        text: "HTML Source",
    },
    {
        value: 'hyperlink',
        text: 'Hyperlink',
    },
    {
        value: 'image-link',
        text: 'Image Link',
    },
    {
        value: "numeric",
        text: "Numeric",
    },
    {
        value: 'count-elements',
        text: 'Element count',
    }
];

function get_preview_metadata(message, id) {
    const select_options = document.getElementById("select_options" + id);
    const selector_input = document.getElementById("selector_input" + id);

    message.preview_type = select_options.selectedIndex;
    message.selector = selector_input.value;
    if (message.preview_type === 2) {
        const attr_input = document.getElementById("attribute_input" + id);
        message.attr_name = attr_input.value;
    }
    return message;
}

function send_preview_message(id) {
    const preview_button = document.getElementById("preview" + id);
    if (preview_button.getAttribute("aria-expanded") === "true") {
        let message = {};
        message.action = "preview";
        message = get_preview_metadata(message, id);
        message.iframe_info = iframe_info[id];
        window.parent.postMessage(message, "*");
    }
}

function receiveMessage(e) {
    switch (e.data.action) {
        case 'loadSidePanel':
            loadSidePanel(e);
            break;


        case 'loadTabsPartPanel':
            logMessage('[IN] loadTabsPartPanel');
            loadSidePanel(e);
            window.panel_mode = e.data.mode;
            break;


        default:
            receiveItem(e);
            // console.warn('Unknown message type:', e.data.type);
    }
}

function loadSidePanel(e) {
    // Inject Translated Texts (i18n)
    document.getElementById("how-to-use").insertAdjacentHTML('beforeend', e.data.texts.partsIntro);
    document.getElementById("how-to-use").setAttribute('href', e.data.texts.partsIntroLink);

    // 모드 정보가 있으면 UI 조정
    if (e.data.mode === 'tabspart') {
        // 모드 정보 저장
        window.panelMode = 'tabspart';

        // 버튼 텍스트 변경
        const runButton = document.getElementById('panel-listly-run');
        if (runButton) {
            runButton.textContent = 'RUN LISTLY TABS';
        }
    } else {
        window.panelMode = 'basic';
    }
}

function receiveItem(e) {
    const item = e.data;
    const action = item.action;
    if (action === "preview") {
        const selectors = document.querySelectorAll(".form-control");
        for (let i = 0; i < selectors.length; i++) {
            if (selectors[i].id.substring(0, 15) === "attribute_input") // ignore attribute input field
                continue;
            if (selectors[i].value === item.selector) {
                const id = selectors[i].id.substring(14);
                const preview_text = document.getElementById("preview_text_content" + id);
                preview_text.textContent = item.data; //.substring(0, PREVIEW_LENGTH);
                //if (item.data.length > PREVIEW_LENGTH) {
                //    preview_text.textContent += "\n...\nShowing first " + PREVIEW_LENGTH + " characters.";
                //}
            }
        }
        return;
    } else if (action != "ListlyPart") { // parent node can send change-selector, remove-selector, etc -> need to ignore
        // logMessage('ignore..');
        return;
    }
    if (item.overwrite_cpath) {
        if (item.merged) {
            // after up/down two selectors are merged, we need to remove the old one (old_cpath)
            const selectors = document.querySelectorAll(".form-control");
            for (let i = 0; i < selectors.length; i++) {
                if (selectors[i].value === item.old_cpath) {
                    const id = selectors[i].id.substring(14);
                    const group_item = document.getElementById("list_group_item" + id);
                    group_item.remove();
                }
            }
        }

        const selectors = document.querySelectorAll(".form-control");
        for (let i = 0; i < selectors.length; i++) {
            if (selectors[i].id.substring(0, 15) === "attribute_input") // ignore attribute input field
                continue;
            if (selectors[i].value === item.overwrite_cpath) {
                selectors[i].oldvalue = item.cpath;
                selectors[i].value = item.cpath;

                const id = selectors[i].id.substring(14);
                const selected_elems_count = document.getElementById("selected_elems_count" + id);
                selected_elems_count.textContent = item.elems_count;
                if (item.merged) {
                    const group_item = document.getElementById('updown_group' + id);
                    if (group_item)
                        group_item.remove();
                }
                send_preview_message(id);
                break;
            }
        }
        return;
    }
    const merged = item.merged;
    const is_iframe = item.is_iframe;
    if (merged || item.old_cpath) {
        // logMessage('When excluding');
        const selectors = document.querySelectorAll("input.form-control");
        for (let i = 0; i < selectors.length; i++) {
            if (selectors[i].value === item.old_cpath) {
                selectors[i].oldvalue = item.cpath;
                selectors[i].value = item.cpath;

                moveCursorOnInput(selectors[i]);

                const id = selectors[i].id.substring(14);
                const selected_elems_count = document.getElementById("selected_elems_count" + id);
                selected_elems_count.textContent = item.elems_count;
                if (merged) {
                    const group_item = document.getElementById('updown_group' + id);
                    if (group_item)
                        group_item.remove();
                }
                if (item.cpath.length === 0) {
                    const group_item = document.getElementById('list_group_item' + id);
                    if (group_item)
                        group_item.remove();
                } else {
                    send_preview_message(id);
                }
                break;
            }
        }
        return;
    }

    const list_group_item = document.createElement("div");
    list_group_item.className = "list-group-item list-group-item-action align-items-start";
    list_group_item.id = "list_group_item" + cnt;

    const close_btn = document.createElement("div");
    const close_btn_i = document.createElement("i");
    close_btn.className = "position-absolute top-0 end-0 mt-2 me-3";
    close_btn_i.className = "fa-solid fa-trash fs-6 close-selection";
    close_btn_i.id = "close_btn" + cnt;
    close_btn_i.style.cursor = "pointer";

    close_btn.addEventListener("click", function(e) {
        const id = e.target.id.substring(9);

        const input_field = document.getElementById("selector_input" + id);
        const message = {};

        message.action = "close-selection";
        message.cpath = input_field.value;
        message.iframe_info = iframe_info[id];

        window.parent.postMessage(message, "*");

        const group_item = document.getElementById("list_group_item" + id);
        group_item.remove();
    });

    close_btn.appendChild(close_btn_i);

    const selector_title = document.createElement("label");
    selector_title.className = "mt-3 mb-1";
    selector_title.textContent = "CSS SELECTOR";

    const copy_selector = document.createElement("span");
    copy_selector.onclick = function() {copySelector(this);};
    copy_selector.style.cursor = 'pointer';
    const copy_selector_icon = document.createElement("i");
    copy_selector_icon.className = "ms-2 fa-regular fa-copy fa-lg";
    copy_selector.appendChild(copy_selector_icon);

    const selected_elems_count = document.createElement("label");
    selected_elems_count.className = "ms-2 mb-1";
    selected_elems_count.id = "selected_elems_count" + cnt;
    selected_elems_count.textContent = item.elems_count;

    const input_group = document.createElement("div");
    input_group.className = "input-group input-group-sm";
    const input_field = document.createElement("input");
    input_field.type = "text";
    input_field.id = "selector_input" + cnt;
    input_field.className = "form-control";
    input_field.placeholder = "CSS Selector";
    input_field.value = item.cpath;
    input_field.oldvalue = item.cpath;
    input_field.addEventListener("input", function(e) {
        const id = e.target.id.substring(14);
        const message = {};
        message.action = "change-selector";
        message.old_selector = e.target.oldvalue;
        message.new_selector = e.target.value; //this.value
        message.iframe_info = iframe_info[id];
        window.parent.postMessage(message, "*");
        e.target.oldvalue = e.target.value;

        // logMessage('writing custom selector');
        moveCursorOnInput(input_field);
    });
    input_group.appendChild(input_field);

    const updown_group = document.createElement("div");
    updown_group.id = "updown_group" + cnt;
    updown_group.className = "mt-1 btn-group d-flex";
    updown_group.role = "group";
    const up_a = document.createElement("a");
    up_a.id = "up_a" + cnt;
    up_a.href = "#";
    up_a.className = "btn btn-outline-dark btn-sm w-100";
    up_a.style.border = "1px solid #ced4da";
    up_a.addEventListener("click", function(e) {
        const id = e.target.id.substring(4);
        const input_field = document.getElementById("selector_input" + id);

        let message = {};
        message.action = "up"; // "reset-selector";
        message.selector = input_field.value;

        // for changing preview text -> https://listly.atlassian.net/browse/LW-598
        const preview_button = document.getElementById("preview" + id);
        if (preview_button.getAttribute("aria-expanded") === "true")
            message = get_preview_metadata(message, id);

        message.iframe_info = iframe_info[id];

        window.parent.postMessage(message, "*");
        moveCursorOnInput(input_field);
    });
    const up_i = document.createElement("i");
    up_i.className = "fas fa-arrow-up";
    up_i.id = "up_i" + cnt;
    up_a.appendChild(up_i);

    const down_a = document.createElement("a");
    down_a.id = "down_a" + cnt;
    down_a.href = "#";
    down_a.className = "btn btn-outline-dark btn-sm w-100";
    down_a.style.border = "1px solid #ced4da";
    down_a.addEventListener("click", function(e) {
        const id = e.target.id.substring(6);
        const input_field = document.getElementById("selector_input" + id);

        let message = {};
        message.action = "down"; // "reset-selector";
        message.selector = input_field.value;

        // for changing preview text -> https://listly.atlassian.net/browse/LW-598
        const preview_button = document.getElementById("preview" + id);
        if (preview_button.getAttribute("aria-expanded") === "true")
            message = get_preview_metadata(message, id);

        message.iframe_info = iframe_info[id];

        window.parent.postMessage(message, "*");
        moveCursorOnInput(input_field);
    });
    const down_i = document.createElement("i");
    down_i.className = "fas fa-arrow-down";
    down_i.id = "down_i" + cnt;

    down_a.appendChild(down_i);

    updown_group.appendChild(up_a);
    updown_group.appendChild(down_a);

    const labelExtract = document.createElement("label");
    labelExtract.className = "mt-3 mb-1";
    labelExtract.textContent = "EXTRACT";

    const selectOptions = document.createElement("select");
    selectOptions.className = "form-select form-select-sm";
    selectOptions.id = "select_options" + cnt;
    for (let option of options) {
        const optionElement = document.createElement("option");
        optionElement.value = option.value;
        optionElement.text = option.text;
        selectOptions.appendChild(optionElement);
    }
    selectOptions.addEventListener("change", function(e) {
        const options = e.target;
        const id = options.id.substring(14);

        // hide preview when changing options
        const preview_text = document.getElementById("collapseExample" + id);
        preview_text.className = "collapse";

        const selected = options.selectedIndex;
        const attr_group = document.getElementById("attribute_group" + id);
        const title = document.getElementById("attribute_title" + id);
        const preview_btn = document.getElementById("preview" + id);

        if (selected === 0) {
            preview_btn.className = "btn btn-outline-dark btn-sm w-100 mb-3 disabled";
        } else {
            preview_btn.className = "btn btn-outline-dark btn-sm w-100 mb-3";
        }

        if (selected === 2) {
            title.removeAttribute("hidden");
            attr_group.removeAttribute("hidden");
        } else {
            title.hidden = "true";
            attr_group.hidden = "true";
        }
    })

    const attr_title = document.createElement("label");
    attr_title.className = "mt-3 mb-1";
    attr_title.textContent = "ATTRIBUTE";
    attr_title.id = "attribute_title" + cnt;
    attr_title.hidden = "true";

    const attr_input_group = document.createElement("div");
    attr_input_group.className = "input-group input-group-sm";
    attr_input_group.hidden = "true";
    attr_input_group.id = "attribute_group" + cnt;

    const attr_input_field = document.createElement("input");
    attr_input_field.type = "text";
    attr_input_field.id = "attribute_input" + cnt;
    attr_input_field.className = "form-control";
    attr_input_field.placeholder = "Attribute to extract";
    attr_input_group.appendChild(attr_input_field);

    const preview_div = document.createElement("div");
    preview_div.className = "mt-1 btn-group d-flex";
    preview_div.role = "group";

    const preview_button = document.createElement("a");
    preview_button.href = "#collapseExample" + cnt;
    preview_button.className = "btn btn-outline-dark btn-sm w-100 mb-3 disabled";
    preview_button.style.border = "1px solid #ced4da";
    preview_button.setAttribute('data-bs-toggle', 'collapse');
    preview_button.innerText = "preview";
    preview_button.id = "preview" + cnt;
    preview_button.addEventListener("click", function(e) {
        const id = e.target.id.substring(7);

        let message = {};
        message.action = "preview";
        message = get_preview_metadata(message, id);
        message.iframe_info = iframe_info[id];

        window.parent.postMessage(message, "*");
    });
    preview_div.appendChild(preview_button);

    const preview_text_div = document.createElement("div");
    preview_text_div.className = "collapse";
    preview_text_div.id = "collapseExample" + cnt;
    const preview_text_content = document.createElement("div");
    preview_text_content.id = "preview_text_content" + cnt;
    preview_text_content.className = "card card-body";
    preview_text_content.textContent = "Anim pariatur cliche reprehenderit";
    preview_text_div.appendChild(preview_text_content);


    list_group_item.appendChild(close_btn);
    list_group_item.appendChild(selector_title);
    list_group_item.appendChild(copy_selector);
    list_group_item.appendChild(selected_elems_count);
    if (is_iframe) {
        iframe_info[cnt] = {
            'src': item.src,
            'name': item.name,
            'title': item.title,
            'id': item.id,
        };

        const labelIsIframe = document.createElement("i");
        labelIsIframe.className = "text-danger fa fa-exclamation-circle mr-1";
        labelIsIframe.title = "Data in IFRAME";
        labelIsIframe.id = "is_iframe" + cnt;
        labelIsIframe.style.paddingLeft = '5px';
        labelIsIframe.setAttribute("data-toggle", "tooltip");
        labelIsIframe.setAttribute("data-placement", "bottom");
        list_group_item.appendChild(labelIsIframe);
    }

    list_group_item.appendChild(input_group);
    list_group_item.appendChild(updown_group);
    list_group_item.appendChild(labelExtract);
    list_group_item.appendChild(selectOptions);
    list_group_item.appendChild(attr_title);
    list_group_item.appendChild(attr_input_group);
    list_group_item.appendChild(preview_div);
    list_group_item.appendChild(preview_text_div);

    list_group_item.addEventListener("mouseenter", function(e) {
        const id = e.target.id.substring(15);
        const message = {};
        message.action = "highlight-selector";
        message.selector = document.getElementById("selector_input" + id).value;
        message.iframe_info = iframe_info[id];

        window.parent.postMessage(message, "*");
    })

    const basket = document.getElementById("data-basket");
    basket.appendChild(list_group_item);
    basket.parentElement.scrollTo(0, basket.parentElement.scrollHeight);
    cnt++;

    // receive new item
    //  -> selector
    // each part is separate selector ?
    // store selectors array in JS?
    // when passing to algorithm -> cpath = arr[0] + ", " + arr[1] + ... ?

    // new click:
    // 1. generate selector for selected part
    // 2. iterate over array of selectors
    // 3.1 check if any of the selectors are same part ?
    // 3.2 -> suggest to merge or merge if we can generate common selector for both? what if same tag only (div)?
    // 4. if we can merge


    // select -> add to iframe
    // if match with any -> suggest to merge two parts to common selector? (preview all parts generated by new common selector)

    // srcollWidth can be measured when the element is rendered. If not, its value is always 0.
    moveCursorOnInput(input_field);
}


function copySelector(element) {
    const input_field = element.closest('div.list-group-item').querySelector('input');
    const selector = input_field.value;
    const message = {
        action: "text_copy",
        text: selector
    };
    window.parent.postMessage(message, "*");
}

function moveCursorOnInput(input_element) {
    /* Move Input's Cursor to the rightmost to show the CSS Selector's change */
    const rightmost = input_element.scrollWidth;
    input_element.scrollLeft = rightmost;
    // logMessage('input.scrollWidth', input_element.scrollWidth);

    // 포커스가 벗어났을 때 스크롤 위치 (scrollLeft) 가 0 으로 초기화됨
    input_element.addEventListener('blur', function() {
        // logMessage('focus out', this.scrollLeft, rightmost);

        // blur 이벤트가 처리되고 나서 스크롤 위치 (scrollLeft) 값을 다시 지정하는 workaround
        // 짧은 지연 후에 스크롤 위치를 다시 설정
        setTimeout(() => {
            this.scrollLeft = rightmost;
        }, 1);
    });
}
