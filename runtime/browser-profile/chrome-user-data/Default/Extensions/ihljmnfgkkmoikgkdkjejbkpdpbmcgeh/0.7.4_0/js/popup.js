// console.log("Initialized: popup.js");


//VARIABLES
let views = {};

let lastView = null;
// let backgroundController = chrome.extension.getBackgroundPage();

const DEBUG_POPUP = false;
const manifest = chrome.runtime.getManifest();
const host = manifest.homepage_url;

let token = null;

//Print out logs
function logMessage(...messages) {
    if (DEBUG_POPUP) {
        console.log(...messages);
    }
}


/* COMMON FUNCTIONS */

function sendMessageToBackground(action, args, callbackOnSuccess, callbackOnError) {
    logMessage("Sending Message to Background: " + action + " " + args);
    chrome.runtime.sendMessage({
        action: action,
        arguments: args
    }, function(response) {
        logMessage("Background replied => " + response.message);
        if (response.success) {
            callbackOnSuccess && callbackOnSuccess(response.data);
        } else {
            callbackOnError && callbackOnError(response.data);
        }
    });
}


async function sendMessageToContent(action, args, callbackOnSuccess, callbackOnError) {
    logMessage("Sending Message to Content: " + action );

    // Get current tab
    // https://developer.chrome.com/docs/extensions/reference/tabs/#get-the-current-tab
    // https://javascript.plainenglish.io/how-to-send-data-between-chrome-extension-scripts-1182ce67b659
    let query_options = { active: true, lastFocusedWindow: true };
    let tabs  = await chrome.tabs.query(query_options);

    chrome.tabs.sendMessage(
        tabs[0].id, 
        { 
            action: action,
            arguments: args
        }, function(response) {
            logMessage("Content replied => " + response.message);

            if (response && response.success) {
                callbackOnSuccess && callbackOnSuccess(response.data);
            } else {
                callbackOnError && callbackOnError(response.data);
            }
        }
    );        
}


function get_cookies(domain) {
    // console.log('domain!', domain);


    // let cookies = await chrome.cookies.getAll({"domain": domain}, function (cookies) {
    //     console.log("@getCookies. Cookies found " +  cookies.length);
    //     // for (let c of cookies) {
    //     //     logMessage("[COOKIE] => " + JSON.stringify(cookie));
    //     //     // r.push({
    //     //     //     name: cookie.name,
    //     //     //     value: cookie.value,
    //     //     //     domain: cookie.domain,
    //     //     //     secure: cookie.secure,
    //     //     //     path: cookie.path
    //     //     // });
    //     //     r.push(cookie);
    //     // };
    //
    // });

    return new Promise((resolve, reject) => {
        chrome.cookies.getAll({"domain": domain}, function (cookies) {
            resolve(cookies);
        });
    });
}


async function renderView(view) {
    logMessage("Rendering view " + view.id + "...");

    let template_url = chrome.runtime.getURL("/html/" + view.html);

    try {
        const response = await fetch(template_url);
        const data = await response.text();

        let localized_html = await translate_msg(data);
        $('#popup-content').html(localized_html); //set html

        view.controller(); //execute controller
    } catch (error) {
        console.error(error);
    }
}

/* ACTIONS */

// function processData() {
//     var data = ['item1', 'item2', 'item3']; // replace with your data

//     $.ajax({
//       url: host + '/ce/tabs/result',
//       type: 'POST',
//       data: JSON.stringify(data),
//       headers: {
//         'Accept': 'application/json',
//         'Content-Type': 'application/json'
//       },
//       cache: false,
//       contentType: 'application/json; charset=utf-8',
//       processData: false,
//       xhrFields: {
//         onprogress: function(e) {
//           var response = e.currentTarget.response;
//           var messages = response.trim().split('\n');
//           messages.forEach(function(message) {
//             logMessage(message); // log each message to console
//           });
//         }
//       },
//       success: function(data) {
//         logMessage('Processing complete');
//       },
//       error: function(xhr, textStatus, errorThrown) {
//         logMessage('Error:', errorThrown);
//       }
//     });
// }

function logIn(email, password, callbackOnTrue, callbackOnFalse) {

    let action = "login";
    let args = {
        email: email,
        password: password,
    };

    let callbackOnSuccess = function(data) {
        // trackEvent('Log In', 'Email');
        // logMessage(data);

        token = data.key;
        loadState();
        callbackOnTrue && callbackOnTrue();
    };

    let callbackOnError = function(data) {
        logMessage("LOGIN ERROR");
        logMessage(data);
        if (data == undefined) {
            renderView(views.offline);
            return;
        }
        callbackOnFalse && callbackOnFalse(data);
    };

    sendMessageToBackground(action, args, callbackOnSuccess, callbackOnError);
}


function logOut() {

    let action = "logout";
    let args = {
        token: token
    };
    let callbackOnSuccess = function() {
        token = null;
        renderView(views.login);
    };
    let callbackOnError = function() {};

    sendMessageToBackground(action, args, callbackOnSuccess, callbackOnError);
}

function createAccount() {

    let action = "signup";
    let args = "";
    let callbackOnSuccess = function() {};
    let callbackOnError = function() {};

    sendMessageToBackground(action, args, callbackOnSuccess, callbackOnError);
}

function forgotPassword() {

    let action = "forgot";
    let args = "";
    let callbackOnSuccess = function() {};
    let callbackOnError = function() {};

    sendMessageToBackground(action, args, callbackOnSuccess, callbackOnError);
}


function goBilling() {
    let action = "goBilling";
    let args = "";
    let callbackOnSuccess = function() {};
    let callbackOnError = function() {};

    sendMessageToBackground(action, args, callbackOnSuccess, callbackOnError);
}

function listlyMultiTabs(action, access_cookie, as_table) {
    logMessage('listlyMultiTabs', action, access_cookie, as_table);

    let args = {
        token: token,
        as_table: as_table,
        access_cookie: access_cookie,
    };

    let callbackOnSuccessContent = function() {
        window.close();
    };
    let callbackOnSuccess = function() {};
    let callbackOnError = function() {};

    // 수정 - 시작
    if (action === 'ListlyTabsPart') {
        // 현재 탭에서만 Side Panel 열기
        sendMessageToContent("ListlyTabsPart", args, callbackOnSuccessContent, callbackOnError);
    } else {
        // 기존 코드 유지
        sendMessageToBackground(action, args, callbackOnSuccess, callbackOnError);
        sendMessageToContent("closePopupMultiTab", {}, callbackOnSuccessContent, callbackOnError);
    }
    // 수정 - 끝
}


function goDataboard() {

    let action = "goDataboard";
    let args = "";
    let callbackOnSuccess = function() {};
    let callbackOnError = function() {};

    sendMessageToBackground(action, args, callbackOnSuccess, callbackOnError);
}


function loadState() {

    let action = "loadState";
    let args = "";

    let callbackOnSuccess = function(data) {
        token = data.token.key;
        // access_cookie = true;
        renderView(views.dashboard);
        // trackEvent("Pageviews", "Logged in");
        // trackUser(data.user, data.confirmed_at);
    };

    let callbackOnError = function(data) {
        if (data && 400 <= data.httpCode < 500) {
            renderView(views.login);
            // trackEvent("Pageviews", "Logged out");
        }

        if (data && (data.httpCode >= 500 || data.httpCode == 0)) {
            renderView(views.offline);
        }
    };

    sendMessageToBackground(action, args, callbackOnSuccess, callbackOnError);
}


function updatePopupState(key, value) {
	/* Whenever clicking one of elements (navtab, access_cookie, as_table), update entire values. */
    // navtab_id: navtab_id,
    // access_cookie: access_cookie,
    // as_table: as_table

    logMessage('updatePopupState', key, value);

    // Retrieve the current data from storage
    chrome.storage.local.get(['popupState'], function (result) {
        let popupState = result.popupState || {}; // Initialize as empty object if not found

        // Update the value for the specified key
        popupState[key] = value;

        // Store the updated data back to storage
        chrome.storage.local.set({ popupState: popupState }, function () {
            if (chrome.runtime.lastError) {
                console.error('Failed to update popup state:', chrome.runtime.lastError);
                return;
            }
            // Success! Call the function you want
        });
    });
}

function getListlyNotice(key) {
    // Retrieve the current data from storage
    return new Promise((resolve, reject) => {
        chrome.storage.local.get(['listlyNotice'], function (result) {
            let listlyNotice = result.listlyNotice || {}; // Initialize as empty object if not found
            logMessage('listlyNotice', listlyNotice);

            // Return the value for the specified key
            resolve(listlyNotice[key]);
        });
    });
}

function getListlyService(key) {
    // Retrieve the current data from storage
    return new Promise((resolve, reject) => {
        chrome.storage.local.get(['listlyService'], function (result) {
            let listlyServiceData = result.listlyService || {}; // Initialize as empty object if not found
            logMessage('listlyServiceData', listlyServiceData);

            // Return the value for the specified key
            resolve(listlyServiceData[key]);
        });
    });
}



function getPopupState(key) {
    // Retrieve the current data from storage
    return new Promise((resolve, reject) => {
        chrome.storage.local.get(['popupState'], function (result) {
            let popupStateData = result.popupState || {}; // Initialize as empty object if not found
            logMessage('getPopupState', popupStateData);

            if (Object.keys(popupStateData).length === 0) {
                let defaultData = {
                    navtabId: 'listly-one',
                    accessCookie: true,
                    asTable: false
                };
                chrome.storage.local.set({ popupState: defaultData }, function () {
                    resolve(defaultData[key]);
                });
            } else {
                // Return the value for the specified key
                resolve(popupStateData[key]);
            }
        });
    });
}


function initCommon() {
    logMessage('initCommon executed');

    let action = "initCommon";
    let args = {};

    let callbackOnSuccess = function() {};
    let callbackOnError = function() {};

    sendMessageToContent(action, args, callbackOnSuccess, callbackOnError);
}


async function Listly(action, access_cookie, as_table) {
    // recieves action == ListlyWhole / ListlyPart/ Pick
    // let args = {
    //     token: token,
    // };

    let query_options = { active: true, lastFocusedWindow: true };
    let tabs = await chrome.tabs.query(query_options);

    if (access_cookie) {
        // @ToDO: imporve the way to parse the domain excluding prefix
        // refer to https://stackoverflow.com/questions/8498592/extract-hostname-name-from-string
        let domain = new URL(tabs[0].url).hostname.replace('www.', '');
        // logMessage(tabs);
        // get the cookies for the domain of selected tab
        let subdomains = domain.split('.').map((str, i, arr) => arr.slice(i).join('.'));
        if(subdomains.length > 2) {
            subdomains = subdomains.slice(0, subdomains.length - 1);
            cookies = await Promise.all(subdomains.map(get_cookies));
            cookies = cookies.flat();
	    } else {
            cookies = await get_cookies(domain);
        }
        // logMessage('domain', domain);
    } else {
        cookies = null;
    }

    let args = {
        token: token,
        url: tabs[0].url,
        as_table: as_table,
        tab_id: tabs[0].id,
        cookies: cookies,
    };

    let callbackOnSuccess = function() {
        // Close Pop-up window After clicking Listly / Pick Buttons
        window.close();
    };
    let callbackOnError = function() {};

    sendMessageToContent(action, args, callbackOnSuccess, callbackOnError);
}



// 팝업 로딩할 때 자동실행
document.addEventListener('DOMContentLoaded', function() {
    // logMessage('popup loaded');

    views = {
        login: {
            id: "login",
            html: "login.html",
            controller: loginController
        },
        dashboard: {
            id: "dashboard",
            html: "dashboard.html",
            controller: dashboardController
        },
        offline: {
            id: "offline",
            html: "offline.html",
            controller: offlineController
        },
    }



    //If this is not the first time, load view according to the last state

    //     renderView(views.login);

    //     renderView(views.dashboard);
    // }

    // logMessage(lastView);

    // sendMSGtoContentScript
    initCommon();

    // sendMSGtoBackground
    loadState();


});
