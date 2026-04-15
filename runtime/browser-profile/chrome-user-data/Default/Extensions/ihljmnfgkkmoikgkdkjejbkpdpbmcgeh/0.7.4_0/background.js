// if you checked "fancy-settings" in extensionizr.com, uncomment this lines

// let settings = new Store("settings", {
//     "sample_setting": "This is how you use Store.js to remember values"
// });
// logMessage("Initialized: background.js");
importScripts('/addon/open-links/background-core.js');
const DEBUG_BACKGROUND = false;

const manifest = chrome.runtime.getManifest();
const host = manifest.homepage_url;
const userLangCode = navigator.language ? navigator.language.substring(0, 2) : 'en';  // 'en-US' -> 'en'


class Dashboard {
    constructor() {
        this.usage = null;
        this.email = null;
    }

    loadDetail(data) {
        this.usage = data.usage;
        this.email = data.email;
        this.payment = data.payment;
    }

}


let dashboard = new Dashboard();


//USER STATUS
let isUserLoggedIn = false;



//Set listeners
chrome.runtime.onMessage.addListener(receiveMessage);

// // When Installed
// chrome.runtime.onInstalled.addListener(function(info){
//     alert("Installed");
// });

function sendMessageToContentFromBackground(tabId, action, args, callbackOnSuccess, callbackOnError) {
    logMessage("Sending Message to Content: " + action );

    // Get current tab
    // https://developer.chrome.com/docs/extensions/reference/tabs/#get-the-current-tab
    // https://javascript.plainenglish.io/how-to-send-data-between-chrome-extension-scripts-1182ce67b659

    chrome.tabs.sendMessage(
        tabId, 
        { 
            action: action,
            arguments: args
        }, function(response) {
            // logMessage("Content replied => " + response);

            if (response && response.success) {
                callbackOnSuccess && callbackOnSuccess(response);
            } else {
                callbackOnError && callbackOnError(response);
            }
        }
    );
}


chrome.runtime.onInstalled.addListener((details) => {
    // https://stackoverflow.com/questions/2399389/detect-chrome-extension-first-run-update/2401788#2401788
    /* https://developer.chrome.com/docs/extensions/reference/runtime/
    chrome.runtime.OnInstalledReason = {CHROME_UPDATE: "chrome_update", INSTALL: "install", SHARED_MODULE_UPDATE: "shared_module_update", UPDATE: "update"}
    */
    // https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/API/runtime/onInstalled

    // const manifest = chrome.runtime.getManifest();
    const currentVersion = manifest.version;
    const previousVersion = details.previousVersion;
    const reason = details.reason;

    const content_scripts = manifest.content_scripts[0];
    const css_files = content_scripts.css;
    const js_files = content_scripts.js;
    const all_frames = content_scripts.all_frames;
    const run_at = content_scripts.run_at;
    const match_about_blank = content_scripts.match_about_blank;

    // logMessage('details of OnInstalled: ', details);
    // logMessage(`Previous Version: ${previousVersion}`);
    // logMessage(`Current Version: ${currentVersion}`);
    // logMessage('reason: ', reason);


    switch (reason) {
        case 'install':
            // logMessage('New User installed the extension.');
            // https://stackoverflow.com/questions/10994324/chrome-extension-content-script-re-injection-after-upgrade-or-install
            // https://conservative-vector.tistory.com/entry/extension%EA%B3%BC-page-%ED%86%B5%EC%8B%A0%ED%95%98%EA%B8%B0
            // https://developer.chrome.com/docs/extensions/mv3/intro/mv3-migration/#host-permissions
            reinject_content_script(js_files, css_files, all_frames, run_at, match_about_blank);
            open_first_run_tab();
            break;
        case 'update':
            reinject_content_script(js_files, css_files, all_frames, run_at, match_about_blank);
            logMessage('User has updated their extension.');
            break;
        case 'chrome_update':
        case 'shared_module_update':
        default:
            logMessage('Other install events within the browser');
            break;
    }

});


function reinject_content_script(content_js_files, content_css_files, all_frames, run_at, match_about_blank){
    /* Not consider inserting files into nested Frames (frame, iframe) yet.
    Add more options (run_at) at manifest v3.

    // https://developer.chrome.com/docs/extensions/reference/tabs/#method-executeScript
    // https://developer.chrome.com/docs/extensions/reference/tabs/#method-insertCSS
    * */

    // logMessage('Installing content script in all tabs.');
    let params = {};

    chrome.tabs.query(params, function gotTabs(tabs){
        for (let i=0; i < tabs.length; i++) {
            let current_tab = tabs[i];

            // insert CSS
            for (let c=0; c < content_css_files.length; c++) {
                // inject only if url matches with http or https
                if (current_tab.url.match(/(http|https):\/\//gi)) {
                    chrome.scripting.insertCSS({
                        target: {
                            tabId: current_tab.id,
                            allFrames: all_frames
                        },
                        files: [content_css_files[c]]    // ["inject.css"]
                    }, result => {
                        let lastErr = chrome.runtime.lastError;
                        if (lastErr) {
                            console.error('tab: ' + current_tab.id + ' lastError: ' + JSON.stringify(lastErr));
                        }
                    });
                }
            }

            // insert JS
            for (let j=0; j < content_js_files.length; j++) {
                // inject only if url matches with http or https
                if (current_tab.url.match(/(http|https):\/\//gi)) {
                    chrome.scripting.executeScript({
                        target: {
                            tabId: current_tab.id,
                            allFrames: all_frames
                        },
                        files: [content_js_files[j]],    // ["inject.js"]
                        // world: "MAIN"    // chrome 95+
                    }, result => {
                        let lastErr = chrome.runtime.lastError;
                        if (lastErr) {
                            console.error('tab: ' + current_tab.id + ' lastError: ' + JSON.stringify(lastErr));
                        }
                    });
                }
            }

        }
    });
}

function open_first_run_tab () {
    chrome.tabs.create({
        url: chrome.runtime.getURL("/html/on_installed/welcome.html")
    });
}

// // When Uninstalled
// const uninstall_url = 'https://listly.io/';
// chrome.runtime.setUninstallURL(uninstall_url, function () {
//     // alert("Uninstalled");
// });


function logMessage(...messages) {
    if (DEBUG_BACKGROUND) {
        console.log(...messages);
    }
}


function receiveMessage(request, sender, sendResponse) {
    switch (request.action) {
        case "login":
            logIn(request.arguments, sendResponse);
            break;
        case "logout":
            logOut(request.arguments, sendResponse);
            break;
        case "signup":
            /* Action would be redefined by django-rest-auth.
              signup ---> signup
            */
            openWebsite(request.action, sendResponse);
            break;
        case "forgot":
            /* Action would be redefined by django-rest-auth.
              forgot ---> password/reset
            */
            openWebsite('password/reset', sendResponse);
            break;
        case "goBilling":
            /* Action would be redefined by django-rest-auth.
              forgot ---> password/reset
            */
            openWebsite('billing', sendResponse);
            break;
        case "goDataboard":
            /* Action would be redefined by django-rest-auth.
              forgot ---> password/reset
            */
            openWebsite('databoard', sendResponse);
            break;
        case "loadState":
            loadState(sendResponse);
            break;
        case "showResult":
            // logMessage('showResult requested');
            // logMessage(request.arguments);

            // datakey = request.arguments.datakey;
            // openWebsite('data?key=' + datakey, sendResponse);
            taskkey = request.arguments.taskkey;
            openWebsite('single?key=' + taskkey, sendResponse);
            break;
        case "showTryResult":
            // logMessage('showTryResult requested');
            // logMessage(request.arguments);
            
            // datakey = request.arguments.datakey;
            // openWebsite('try/data?key=' + datakey, sendResponse);
            taskkey = request.arguments.taskkey;
            openWebsite('try/single?key=' + taskkey, sendResponse);
            break;
        // case "goRating":
        //     const url = 'https://chrome.google.com/webstore/detail/listly-web-scraper/ihljmnfgkkmoikgkdkjejbkpdpbmcgeh/reviews?utm_source=extension';
        //     openURL(url, sendResponse);
        //     break;
        case 'end_selector':
            logMessage('end_selector: message received in background');
            logMessage(request.arguments);
            const tab_id = request.arguments.tab_id;
            endSelector(tab_id, sendResponse);
            break;
        case "getAllTabs":
            getAllTabs(request.arguments, sendResponse);
            break;
        case "getPartTabs":
            getPartTabs(request.arguments, sendResponse);
            break;
        // 수정 - 시작
        case "getSimilarTabsCount":
            getSimilarTabsCount(sendResponse);
            break;
        case "getTabsPartData":
            getTabsPartData(request.arguments, sendResponse);
            break;
        // 수정 - 끝
        case "reloadDashboard":
            reloadDashboard(request.arguments, sendResponse);
            break
        case "newTabs":
            sendProcessedTabs(request.arguments);
            break;
        // case "addFrameInfo":
        //     addFrameInfo(request.arguments, sendResponse);
        //     break;
        //
        // case "loadFrameInfo":
        //     sendResponse({
        //         success: true,
        //         data: page_info
        //     });
        //     break;

        default:
            return false; //No need to wait for 'sendResponse'
    }
    return true; //call 'sendResponse' later
}

/**
 * 현재 활성 탭과 동일한 도메인(또는 로컬 파일)의 탭들을 찾습니다.
 * @param {Object} selected_tab - 현재 활성 탭 객체 (배열이 아닌 단일 탭)
 * @returns {Object} { similar_tabs, main_tab_domain, isLocalFile }
 */
async function getSimilarTabs(selected_tab) {
    const isLocalFile = selected_tab.url.startsWith('file://');
    const main_tab_domain = isLocalFile
        ? "localhost"
        : new URL(selected_tab.url).hostname.replace('www.', '');

    let similar_tab_option;
    if (isLocalFile) {
        similar_tab_option = { lastFocusedWindow: true, url: ["file://*/*"] };
    } else {
        similar_tab_option = { lastFocusedWindow: true, url: [`*://*.${main_tab_domain}/*`] };
    }

    const similar_tabs = await chrome.tabs.query(similar_tab_option);

    return {
        similar_tabs,
        main_tab_domain,
        isLocalFile
    };
}

function sendProcessedTabs(data) {
    let callbackOnSuccess = function() {};
    let callbackOnError = function() {};
    chrome.tabs.sendMessage(
        data.tabId, 
        {
            action: "newReadyTab",
            arguments: data,
        }, function(response) {

            if (response && response.success) {
                callbackOnSuccess && callbackOnSuccess(response.data);
            } else {
                callbackOnError && callbackOnError(response.data);
            }
        }
    );
    sendResponse({
        success: true,
        message: "New processed tab"
    });
}


// https://blog.shahednasser.com/chrome-extension-tutorial-migrating-to-manifest-v3-from-v2/
// https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch
async function reloadDashboard(data, sendResponse) {
    chrome.tabs.remove(
        data.reloadTabId
    );
    logMessage('UPDATED', data.folderName)
    openWebsite(`databoard?folder=${encodeURIComponent(data.folderName)}`, sendResponse);
    let tabOption = { active: true, lastFocusedWindow: true };
    let selected_tab = await chrome.tabs.query(tabOption);
    await new Promise(resolve => setTimeout(resolve, 1500));

    chrome.tabs.reload(selected_tab[0].id)
    sendResponse({
        success: true,
        message: "All tabs are processed",
        data: 5
    });
}

function get_cookies(domain) {
    return new Promise((resolve, reject) => {
        chrome.cookies.getAll({"domain": domain}, function (cookies) {
            resolve(cookies);
        });
    });
}

function get_csrftoken(domain) {
    return new Promise((resolve, reject) => {
        chrome.cookies.get({url: domain, name: "csrftoken"}, function(cookie) {
            resolve(cookie)
        })
    });
}

async function getUserSubscription() {
    var storageResult = new Promise(function(resolve, reject){
        chrome.storage.local.get(['listlyService'], function(result){
            resolve(result.listlyService.payment.service);
        })
    });

    const payment = await storageResult;
    return payment
}

function sendToContent(tab_id, action, args, successFunction, errorFunction) {
    chrome.tabs.sendMessage(
        tab_id,
        {
            action: action,
            arguments: args,
        }, function(res) {
            if (res && res.success) {
                // data_to_backend.push(res.data);
                // logMessage(res.data.url, res.data.selected_path, 'YOOOOOOOOO');
                // resolve();
                successFunction(res)
            } else {
                // data_to_backend.push(res.data);
                // logMessage(res.message);
                // // reject();
                // resolve()
                errorFunction(res)
            }
        }
    );
}

function executeLoadingScript(tab_id, tabs_length) {
    chrome.scripting.executeScript(
        {
        target: {tabId: tab_id},
        files: ['js/dashboard_loading.js'],
        },
        () => {
            let successFirstFunction = function(r) {
                logMessage(r.data);
            }
            let errorFirstFunction = function(r) {
                console.error(r.data);
            }
            let arg_loading = {
                tabId: tab_id,
                length: tabs_length,
                type: 2
            }
            sendToContent(tab_id, 'loading', arg_loading, successFirstFunction, errorFirstFunction)
        }
    );
}


async function executeTabsLogic(res, similar_tabs, selected_tab, second_action) {
    let promises = [];

    for (let i = 0; i < similar_tabs.length; i++) {
        logMessage('similarTab URL (executeTabLogic)', similar_tabs[i].url);
        // if (selected_tab[0].id !== similar_tabs[i].id) {
        //     res.data.tab_id = similar_tabs[i].id;
        //     let tabDataPromise = new Promise(((index) => (resolve, reject) => {
        //         let successFunction = function (r) {
        //             const tab_data = r.data;
        //             resolve({index, tab_data});
        //         };
        //         let errorFunction = function (r) {
        //             // save response data to data_to_backend even when error occurs
        //             logMessage(r.message);
        //             const tab_data = r.data;
        //             resolve({index, tab_data});
        //         };
        //         // logMessage('ID: ', similar_tabs[i].id);
        //         sendToContent(similar_tabs[i].id, second_action, res.data, successFunction, errorFunction);
        //     })(i));
        //     promises.push(tabDataPromise);
        // } else {
        //     logMessage('It is the same tab');
        // }

        /* Collect all tabs' data in turns */
        res.data.tab_id = similar_tabs[i].id;
        res.data.source_tab = selected_tab[0].id == similar_tabs[i].id;
        let tabDataPromise = new Promise(((index) => (resolve, reject) => {
            let successFunction = function (r) {
                logMessage('tabDataPromise-successFunction');
                logMessage(r.data, 'DATAA')
                const tab_data = r.data;
                resolve({index, tab_data});
            };
            let errorFunction = function (r) {
                // save response data to data_to_backend even when error occurs
                logMessage('tabDataPromise-errorFunction');
                logMessage(r.data, 'DATAA')
                const tab_data = r.data;
                resolve({index, tab_data});
            };
            // logMessage('ID: ', similar_tabs[i].id);
            sendToContent(similar_tabs[i].id, second_action, res.data, successFunction, errorFunction);
        })(i));
        promises.push(tabDataPromise);
    }

    function sortResultsByIndex(results) {
    /* Function to sort the results based on the original indices
    Running promises in turns don't preserve the result order because of different speeds responding from each tab.
    It is reliable to re-order the results by the initial order of similar_tabs. */
        return results
            .sort((a, b) => a.index - b.index)
            .map((item) => item.tab_data);
    }

    // Use Promise.all() to await all promises and maintain the order
    const tabs_data = await Promise.all(promises)
        .then((results) => {
            return sortResultsByIndex(results); // Return the sorted results
        })
        .catch((error) => {
            logMessage(error);
        });

    return tabs_data;
}

// getPartTabs() background -> sendMessage('sourceTab') content -> data, success, message background ->
// executeTabsLogic(data) from each tab -> sendMessage() for each tab content -> data(html), success, message from each tab background -> 

async function getPartTabs(args, sendResponse) {
    const cookie = await get_csrftoken(host);
    const csrf_token = cookie.value;
    // args.cookie = cookie;   // @Changmin: Where is it going to be used?
    args.csrfToken = csrf_token;

    let query_all_tabs_options = { lastFocusedWindow: true };
    let all_tabs = await chrome.tabs.query(query_all_tabs_options);

    let first_action = 'selectPartSourceTab';
    let second_action = 'selectPartTabs';

    let callbackOnSuccess = function() {};
    let callbackOnError = function() {};

    let tab_active_option = { active: true, lastFocusedWindow: true };
    let selected_tab = await chrome.tabs.query(tab_active_option);
    // const similar_tabs = [selected_tab[0]]

    if (args.access_cookie) {
        let domain = new URL(selected_tab[0].url).hostname.replace('www.', '');

        // get the cookies for the domain of selected tab
        cookies = await get_cookies(domain);
    } else {
        cookies = null;
    }

    // chrome.tabs.create({'url': chrome.runtime.getURL("/html/loading.html"), "selected": true});

    // let dashboard_tab = await chrome.tabs.query({ active: true, lastFocusedWindow: true });


    // 헬퍼 함수를 사용하여 유사 탭 가져오기
    const { similar_tabs, main_tab_domain, isLocalFile } = await getSimilarTabs(selected_tab[0]);

    logMessage('DATA SIMILAR TABS ', similar_tabs);
    logMessage('DATA SIMILAR TABS LENGTH ', similar_tabs.length);

    // const user_plan = await getUserSubscription();
    // logMessage('user_plan', user_plan);

    // /* Limit the number of Tabs extraction */
    // if (user_plan.startsWith('business')) {
    //     similar_tabs = similar_tabs.slice(0, 30);
    // } else {
    //     similar_tabs = similar_tabs.slice(0, 10);
    // }

    args.cookies = cookies;
    args.url = selected_tab[0].url;
    args.tab_id = selected_tab[0].id;
    // args.all_tabs = tabs;
    // args.dashboard_tab_id = dashboard_tab[0].id;
    args.tabsLength = similar_tabs.length;

    // let main_promise = [];


    /* selecting arguments from the active tab, and in the callback using these arguments execute on other tabs
    */
    let first_promise = new Promise((resolve, reject) => {
        chrome.tabs.sendMessage(
            selected_tab[0].id,
            {
                action: first_action,
                arguments: args,
            }, async function(response) {
                // This response is returned when submitting Listly Part. So, it should be always "success: true".
                if (response && response.success) {
                    if (Object.keys(response.data).length !== 0) {
                        chrome.tabs.create({'url': chrome.runtime.getURL("/html/loading.html"), "selected": true});

                        let dashboard_tab = await chrome.tabs.query({ active: true, lastFocusedWindow: true });
                        response.data.dashboard_tab_id = dashboard_tab[0].id;

                        executeLoadingScript(dashboard_tab[0].id, response.data.tabsLength);

                        /* Collect all tabs' data in turns */
                        const tabs_data = await executeTabsLogic(response, similar_tabs, selected_tab, second_action);
                        logMessage('tabs_data', tabs_data);

                        // @Changmin: Promises.all() mixes the orders of result. It doesn't preserve the sequential orders inan array.
                        // try {
                        //     await Promise.all(promises);
                        // } catch(e) {
                        //     logMessage(e);
                        // }

                        resolve(tabs_data);
                    } else {
                        // No response.data
                        logMessage('No source found');
                    }
                } else {
                    callbackOnError && callbackOnError(response.data);
                    reject();
                }
            }
        );
    });

    // @Changmin: "main_promise" have one promise. No need to use Promise.all().
    // main_promise.push(first_promise);
    // await Promise.all(main_promise);
    let data_to_backend = await first_promise;

    // /* Limit the number of Tabs extraction */
    // if (user_plan.startsWith('business')) {
    //     data_to_backend = data_to_backend.slice(0, 30);
    // } else {
    //     data_to_backend = data_to_backend.slice(0, 10);
    // }

    const folder_name = generateFolderName(main_tab_domain);
    const complete_data = {
        csrfToken: csrf_token,
        token: args.token,
        data: data_to_backend,
        folderName: folder_name
    }
    logMessage('DATA to BACKEND length', data_to_backend.length, data_to_backend);

    fetch(host + '/ce/tabs/result', {
        method: 'POST',
        headers: {
            'Accept': 'application/json',
            'Content-Type': 'application/json',
            'Authorization': 'Token ' + args.token,
        },
        body: JSON.stringify(complete_data),
        cache: 'no-cache',
        contentType: 'application/json; charset=utf-8',
        processData: false
    })
    .then(function(response) {
        var reader = response.body.getReader();
        var decoder = new TextDecoder();
        // let folder_name = '';
        let source_taskkey = '';

        function readStream() {
            return reader.read().then(function(result) {
                if (result.done) {
                    // logMessage('Processing complete', folder_name);
                    logMessage('Processing complete', source_taskkey);
                    let arg_back = {
                        tabId: data_to_backend[0].dashboard_tab_id,
                        readyTabs: data_to_backend.length - 1
                    }

                    let callbackOnSuccess = function(r) {
                        logMessage(r.message);
                    }
                    let callbackOnError = function(r) {
                        logMessage(r);
                    }

                    sendToContent(data_to_backend[0].dashboard_tab_id, 'newReadyTab', arg_back, callbackOnSuccess, callbackOnError);
                    setTimeout(() => {
                        chrome.tabs.remove(data_to_backend[0].dashboard_tab_id);
    
                        // if (complete_data.token) {
                        //     openWebsite(`databoard?folder=${encodeURIComponent(folder_name)}`, sendResponse);
                        // } else {
                        //     openWebsite(`try/multitabs/data?folder=${encodeURIComponent(folder_name)}`, sendResponse);
                        // }
                        openWebsite(`single?key=${encodeURIComponent(source_taskkey)}`, sendResponse);

                    }, 300);
                    return;
                }
                
                var messages = decoder.decode(result.value).trim().split('\n');
                logMessage(messages);
                let filteredArray = messages.filter(Boolean);
                logMessage('Filtered array: ', filteredArray);

                const json_data = filteredArray[filteredArray.length - 1].slice(filteredArray[filteredArray.length - 1].indexOf('{'), filteredArray[filteredArray.length - 1].lastIndexOf('}') + 1);
                const parsed_data = JSON.parse(json_data);
                logMessage('parsed response data', parsed_data);
                // folder_name = parsed_data.folderName;
                source_taskkey = parsed_data.sourceTaskkey;

                return readStream();
            });
        }

        return readStream();
    })
    .catch(function(error) {
        logMessage('Error:', error);
    });
}

async function getAllTabs(args, sendResponse) {
    chrome.storage.local.remove("processed_tabs");
    let baseFolderName = 'Listly-Whole';
    const folderName = generateFolderName(baseFolderName);
    const folder = await createFolder(folderName, args);

    // const folderId = await getFolderId(folderName)
    // logMessage('FOLDER ID:', folderId)

    args.folderId = folder.folderId;
    args.csrfToken = folder.csrfToken;
    args.folderName = folderName;


    // 수정: file:// 프로토콜 명시적 포함
    let query_options = { lastFocusedWindow: true, url: [
        "file:///*.html",
        "http://*/*",
        "https://*/*"
    ] }
    let tabs = await chrome.tabs.query(query_options);

    // 같은 패턴으로 언로드된 탭도 수정
    let unloadedQueryOptions = { lastFocusedWindow: true, url: [
        "file:///*.html",
        "http://*/*", 
        "https://*/*"
    ], status: "unloaded" }


    let unloadedTabs = await chrome.tabs.query(unloadedQueryOptions);
    if (unloadedTabs.length > 0) {
        unloadedTabs.forEach((tab) => chrome.tabs.reload(tab.id));
        await new Promise(resolve => setTimeout(resolve, 4000));
    }
    // await new Promise(resolve => setTimeout(resolve, 2500));

    // let payment = await getUserSubscription();

    let tabsLengthForUser = 30;
    let action = 'processAllTabs';

    // if (payment === "business") {
    //     tabsLengthForUser = 15;
    // }
    if (tabs.length < 30) tabsLengthForUser = tabs.length

    // openWebsite('databoard', sendResponse);
    chrome.tabs.create({'url': chrome.runtime.getURL("/html/loading.html"), "selected": true});

    let dashboard_tab = await chrome.tabs.query({ active: true, lastFocusedWindow: true });

    for (let i = 0; i < tabsLengthForUser; i++) {
        let callbackOnSuccess = function() {};
        let callbackOnError = function() {};

        if (args.access_cookie) {
            let domain = new URL(tabs[i].url).hostname.replace('www.', '');
    
            // get the cookies for the domain of selected tab
            cookies = await get_cookies(domain);
        } else {
            cookies = null;
        }

        args.cookies = cookies;
        args.url = tabs[i].url;
        args.tab_id = tabs[i].id;
        args.dashboard_tab_id = dashboard_tab[0].id
        args.tabsLength = tabsLengthForUser

        chrome.tabs.sendMessage(
            tabs[i].id, 
            {
                action: action,
                arguments: args,
            }, function(response) {
    
                if (response && response.success) {
                    callbackOnSuccess && callbackOnSuccess(response.data);
                } else {
                    callbackOnError && callbackOnError(response.data);
                }
            }
        );
    }

    // let dashboard_tab = await chrome.tabs.query({ active: true, lastFocusedWindow: true });
    logMessage(dashboard_tab, dashboard_tab[0].id)
    chrome.scripting.executeScript(
        {
          target: {tabId: dashboard_tab[0].id},
          files: ['js/dashboard_loading.js'],
        },
        () => {
            chrome.tabs.sendMessage(
                dashboard_tab[0].id,
                {
                    action: 'loading',
                    arguments: {
                        tabId: dashboard_tab[0].id,
                        length: tabsLengthForUser,
                        type: 1
                    }
                }, function(response) {
                    if (response && response.success) {
                        logMessage(response.data);
                    } else {
                        console.error(response.data);
                    }
                }
            )
        }
    );
}

function logIn(args, sendResponse) {
    const url = host + '/ce/login';
    const data = {
        "email": args.email,
        "password": args.password
    };

    fetch(url, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify(data),
    })
    .then(response => {
        if (!response.ok) {
            logMessage('Network response was not ok. Status: ' + response.status);
        }
        return response.json();
    })
    .then(data => {
        logMessage("LOGIN: response data");
        logMessage(data);

        if (data.key) {
            isUserLoggedIn = true;
            logMessage("LOGIN: logged in successfully");

            // 먼저 유저 정보를 가져온 후 broadcastAuthState 호출
            fetch(host + '/ce/user', {
                method: 'GET',
                headers: {
                    'Authorization': 'Token ' + data.key,
                    'Content-Type': 'application/json',
                }
            })
            .then(response => response.json())
            .then(userData => {
                // 전체 유저 데이터로 broadcastAuthState 호출
                broadcastAuthState(true, userData);
                sendResponse({
                    success: true,
                    message: "LOGIN: logged in successfully",
                    data: data
                });
            });
        } else {
            logMessage("LOGIN: could not logged in");
            sendResponse({
                success: false,
                message: "LOGIN: could not logged in",
                data: data
            });
        }
    })
    .catch((error) => {
        console.error('Error:', error);
        logMessage("LOGIN: could not logged in");
        sendResponse({
            success: false,
            message: "LOGIN: could not logged in",
            data: error.message
        });
    });
}

function logOut(args, sendResponse) {
    logMessage("LOGOUT: loggin out...");

    // $.ajax({
    //     type: 'POST',
    //     headers: {
    //         'Authorization': 'Token ' + args.token,
    //     },
    //     url: host + '/ce/logout',
    //     success: function(data, status, xhr) {
    //         logMessage("LOGOUT: logged out successfully");
    //         isUserLoggedIn = false;
    //         sendResponse({
    //             success: true,
    //             message: "LOGOUT: logged out successfully"
    //         });
    //     },
    //     error: function(xhr, type, exception) {
    //         logMessage("LOGOUT: could not logged out");
    //         sendResponse({
    //             success: false,
    //             message: "LOGOUT: could not logged out"
    //         });
    //     }
    // });

    const url = host + '/ce/logout';

    fetch(url, {
        method: 'POST',
        headers: {
            'Authorization': 'Token ' + args.token,
        }
    })
    .then(response => response.json())
    .then(data => {
        logMessage("LOGOUT: logged out successfully");
        isUserLoggedIn = false;

        // 로그아웃 성공 시 모든 관련 상태 초기화
        chrome.storage.local.remove(['listlyService'], function() {
            // storage 초기화 후 broadcastAuthState 호출
            broadcastAuthState(false);
        });

        sendResponse({
            success: true,
            message: "LOGOUT: logged out successfully"
        });
    })
    .catch((error) => {
        logMessage("LOGOUT: could not logged out");
        sendResponse({
            success: false,
            message: "LOGOUT: could not logged out"
        });
    });
}


function openWebsite(action, sendResponse) {
    logMessage("TAB: opening Website...");
    let url = host + '/' + action;

    chrome.tabs.create({
        "url": url,
        "selected": true
    });
}


function openURL(url, sendResponse) {
    logMessage("TAB: opening URL...");
    chrome.tabs.create({
        "url": url,
        "selected": true
    });
}



function loadState(sendResponse) {
    logMessage("STATE: getting user info...");
    const url = host + '/ce/user';

    fetch(url, {
        method: 'GET',
        credentials: 'same-origin', // Default: 동일 출처의 쿠키만 포함 -> 웹 페이지에서 얻은 쿠키로 세션 재사용
        headers: {
            'Content-Type': 'application/json',
        }
    })
    .then(response => {
        if (!response.ok) {
            logMessage('Network response was not ok. Status: ' + response.status);
        }
        return response.json();
    })
    .then(data => {
        logMessage("User Info:");
        logMessage(data);
        // data == user detail == {email: "", usage: {}, token: {}, payment: {}}

        // Save Listly Notice
        if (data.notices) { // "notices" key will always exist. this condition is to prevent unexpected error.
            let notice = data.notices[userLangCode] || null; // userLangCode에 해당하는 notice가 없으면 null 사용
            chrome.storage.local.set({ listlyNotice: notice }, function() {});
            logMessage("Listly Notice", data.notices[userLangCode]);
        }

        if (data.token) {
            logMessage("STATE: user info loaded successfully");
            isUserLoggedIn = true;
            dashboard.loadDetail(data);

            chrome.storage.local.set({ listlyService: data }, function() {});
            sendResponse({
                success: true,
                message: "STATE: user info loaded successfully",
                data: data
            });
        } else {
            sendResponse({
                success: false,
                message: "STATE: no user info",
                data: data
            });
        }
    })
    .catch((error) => {
        console.error('Error:', error);
        logMessage("STATE: user info could not be loaded");
        isUserLoggedIn = false;
        sendResponse({
            success: false,
            message: "STATE: user info could not be loaded",
            data: error.message
        });
    });



    // $.ajax({
    //     type: 'GET',
    //     url: host + '/ce/user',
    //     success: function(data, status, xhr) {
    //         // data == user detail == {email: "changmin@ahra.io", usage: Object, token: "a1b2c3~"}
    //         logMessage("STATE: user info loaded successfully");
    //         isUserLoggedIn = true;
    //
    //         dashboard.loadDetail(data);
    //
    //         sendResponse({
    //             success: true,
    //             message: "STATE: user info loaded successfully",
    //             data: data
    //         });
    //     },
    //     error: function(xhr, type, exception) {
    //         logMessage("STATE: user info could not be loaded");
    //
    //         isUserLoggedIn = false;
    //         // selectedComboID = "";
    //         // soundController.stopAll();
    //         // stopTimer();
    //
    //         sendResponse({
    //             success: false,
    //             message: "STATE: user info could not be loaded",
    //             data: {
    //                 httpCode: xhr.status
    //             }
    //         });
    //     }
    // });
}


function endSelector(tab_id, sendResponse) {
    // sendMessageToContent()

    logMessage('endSelector: tab_id' + tab_id);

    chrome.tabs.sendMessage(
        tab_id, {action: 'endSelector'}, function() {}
    );

    // chrome.tabs.query({
    //     active: true,
    //     // currentWindow: true,
    //     lastFocusedWindow: true
    // }, function(tabs) {
    //         logMessage('tab_id query', tabs[0].id);
    //
    //         chrome.tabs.sendMessage(
    //             tabs[0].id, {action: 'endSelector'}, function () {
    //             }
    //         );
    // });



    sendResponse({
        success: true,
    })
}

// function addFrameInfo(args, sendResponse) {
//
//     // logMessage(args);
//     // {
//     //     'url': src,
//     //     'xywh': [xx, yy, width, height],
//     // };
//
//     page_info.frames['urls'].push(args.url);
//     page_info.frames['xywhs'].push(args.xywh);
//
//     // let data = {
//     //     'urls': [],
//     //     'xywhs': [],
//     // };
//
//
//
//     sendResponse({
//         success: true,
//         message: "Frame Information saved in background",
//     });
// }

function generateFolderName(no_www_domain_name) {
    // 수정 시작 - 로컬 파일 확인
    let sitename = no_www_domain_name;
    if (sitename === "localhost") {
        sitename = "local";
    } else {
        sitename = no_www_domain_name.slice(0, 6);
    }
    // 수정 끝

    const now = new Date();
    const month = String(now.getMonth() + 1).padStart(2, '0'); // Months are zero-based, so add 1
    const day = String(now.getDate()).padStart(2, '0');
    const hour = String(now.getHours()).padStart(2, '0');
    const minute = String(now.getMinutes()).padStart(2, '0');
    const second = String(now.getSeconds()).padStart(2, '0');
    const formattedLocaltime = month + day + '_' + hour + minute;
    // logMessage(formattedLocaltime);
    return sitename + ' ' + formattedLocaltime;
}


function broadcastAuthState(isLoggedIn, userData = null) {
    // userData 유효성 검증 추가
    if (isLoggedIn && (!userData || !userData.email)) {
        console.error('Invalid user data in broadcastAuthState:', userData);
        return;
    }

    // 먼저 chrome.storage에 최신 상태 저장
    if (isLoggedIn && userData) {
        chrome.storage.local.set({ listlyService: userData }, function() {
            // storage 업데이트 완료 확인
            chrome.storage.local.get(['listlyService'], function(result) {
                if (!result.listlyService || !result.listlyService.email) {
                    console.error('Failed to save user data:', result);
                    return;
                }

                // 데이터가 제대로 저장된 것을 확인한 후 탭에 메시지 전송
                chrome.tabs.query({}, function (tabs) {
                    tabs.forEach(function (tab) {
                        if (tab.url && tab.url.includes('download.html')) {
                            chrome.tabs.sendMessage(tab.id, {
                                action: 'authStateChanged',
                                isLoggedIn: isLoggedIn,
                                userData: result.listlyService  // 저장된 데이터 사용
                            });
                            setTimeout(() => {
                                chrome.tabs.reload(tab.id);
                            }, 200);  // 지연 시간을 좀 더 늘림
                        }
                    });
                });
            });
        });
    } else {
        // 로그아웃의 경우
        chrome.storage.local.remove(['listlyService'], function() {
            chrome.tabs.query({}, function (tabs) {
                tabs.forEach(function (tab) {
                    if (tab.url && tab.url.includes('download.html')) {
                        chrome.tabs.sendMessage(tab.id, {
                            action: 'authStateChanged',
                            isLoggedIn: false
                        });
                        setTimeout(() => {
                            chrome.tabs.reload(tab.id);
                        }, 100);
                    }
                });
            });
        });
    }
}




// 수정 - 시작
async function getTabsPartData(args, sendResponse) {
    logMessage('[BG] getTabsPartData - Starting with arguments:',
                {token: args.token ? 'exists' : 'none',
                 parts_count: args.parts ? args.parts.length : 0,
                 tab_id: args.tab_id});

    const cookie = await get_csrftoken(host);
    const csrf_token = cookie.value;
    args.csrfToken = csrf_token;

    // 현재 창의 모든 탭 가져오기
    let query_all_tabs_options = { lastFocusedWindow: true };
    let all_tabs = await chrome.tabs.query(query_all_tabs_options);

    // 활성 탭 가져오기
    let tab_active_option = { active: true, lastFocusedWindow: true };
    let selected_tab = await chrome.tabs.query(tab_active_option);

    // 쿠키 처리
    let cookies = null;
    if (args.access_cookie) {
        let domain = new URL(selected_tab[0].url).hostname.replace('www.', '');
        cookies = await get_cookies(domain);
    }

    // 로딩 화면 생성
    chrome.tabs.create({'url': chrome.runtime.getURL("/html/loading.html"), "selected": true});
    let dashboard_tab = await chrome.tabs.query({ active: true, lastFocusedWindow: true });


    // 헬퍼 함수를 사용하여 유사 탭 가져오기
    const { similar_tabs, main_tab_domain, isLocalFile } = await getSimilarTabs(selected_tab[0]);
    logMessage('[BG] getTabsPartData - Main tab is local file:', isLocalFile);
    logMessage('[BG] getTabsPartData - Found similar tabs:', similar_tabs.length);

    // 인자 준비
    args.cookies = cookies;
    args.url = selected_tab[0].url;
    args.tab_id = selected_tab[0].id;
    args.dashboard_tab_id = dashboard_tab[0].id;
    args.tabsLength = similar_tabs.length;

    // 로딩 화면 초기화
    executeLoadingScript(dashboard_tab[0].id, similar_tabs.length);

    // 수정 - 시작: 기존 Tabs Part와 동일한 데이터 구조 사용
    let data_to_backend = [];

    // 첫 번째 탭 데이터 (소스 탭)
    const sourceTabData = {
        token: args.token,
        as_table: args.as_table,
        access_cookie: args.access_cookie,
        csrfToken: csrf_token,
        cookies: cookies,
        url: args.url,
        tab_id: args.tab_id,
        tabsLength: similar_tabs.length,
        type: 2,    // (필수값) task_type: PART
        is_iframe: false,
        html: args.html,  // preview_type이 적용된 HTML
        doc_width: args.doc_width || 0,
        doc_height: args.doc_height || 0,
        selected_path: args.selected_path || '',
        selected_xywh: args.selected_xywh || {x: 0, y: 0, w: 0, h: 0},
        client: args.client || {
            lang: navigator.language,
            user_agent: navigator.userAgent,
            referrer: '',
            viewport_w: 0,
            viewport_h: 0
        },
        dashboard_tab_id: dashboard_tab[0].id,
        source_tab: true,
        preview_types: args.preview_types,  // preview_type 정보 추가
        multiple_items: args.multiple_items
    };


    data_to_backend.push(sourceTabData);

    // 다른 탭 데이터 수집
    for (let i = 0; i < similar_tabs.length; i++) {
        // 현재 탭은 이미 처리했으므로 건너뜀
        if (similar_tabs[i].id === selected_tab[0].id) continue;

        logMessage('[BG] getTabsPartData - Processing tab:', similar_tabs[i].id);

        try {
            // 수정: 모든 프레임 응답을 수집하는 방식으로 변경
            let allResponses = [];

            // 프레임 응답 수집 타이머 설정
            let collectingResponses = true;
            setTimeout(() => {
                collectingResponses = false;
            }, 8000); // 8초 동안 응답 수집

            // 메시지 리스너 설정
            const responsePromise = new Promise((resolve) => {
                // 탭의 모든 프레임에 메시지 전송
                chrome.tabs.sendMessage(
                    similar_tabs[i].id,
                    {
                        action: "selectTabsPartTab",
                        arguments: {
                            ...args,
                            tab_id: similar_tabs[i].id,
                            processOnlyMainFrame: false,
                            collectAllResponses: true
                        }
                    }
                );

                // 응답 리스너 함수
                function responseListener(message, sender, sendResponseFunc) {
                    // 현재 처리 중인 탭에서 온 응답만 처리
                    if (sender.tab && sender.tab.id === similar_tabs[i].id &&
                        message.action === "tabsPartResponse") {

                        logMessage('[BG] Response from frame:', {
                            tabId: sender.tab.id,
                            frameId: sender.frameId,
                            success: message.success,
                            foundElements: message.data?.found_elements
                        });

                        // 응답 저장
                        allResponses.push({
                            frameId: sender.frameId,
                            response: message
                        });

                        // 응답이 성공적이고 요소를 찾았다면 바로 리스너 제거
                        if (message.success && message.data && message.data.found_elements) {
                            chrome.runtime.onMessage.removeListener(responseListener);
                            resolve(message);
                            return;
                        }

                        // 응답 수집이 끝났고 더 이상 응답이 없는 경우
                        if (!collectingResponses) {
                            chrome.runtime.onMessage.removeListener(responseListener);

                            // 성공적인 응답 찾기
                            const successResponse = allResponses.find(r =>
                                r.response.success && r.response.data && r.response.data.found_elements);

                            if (successResponse) {
                                resolve(successResponse.response);
                            } else {
                                resolve(null);
                            }
                        }

                        // 계속 다른 응답 기다리기
                        return true;
                    }
                    return false;
                }

                // 메시지 리스너 등록
                chrome.runtime.onMessage.addListener(responseListener);

                // 타임아웃 설정
                setTimeout(() => {
                    chrome.runtime.onMessage.removeListener(responseListener);

                    // 성공적인 응답 찾기
                    const successResponse = allResponses.find(r =>
                        r.response.success && r.response.data && r.response.data.found_elements);

                    if (successResponse) {
                        resolve(successResponse.response);
                    } else {
                        logMessage('[BG] getTabsPartData - Timeout with all responses:', allResponses.length);
                        resolve(null);
                    }
                }, 10000); // 10초 타임아웃
            });

            // 응답 처리
            const finalResponse = await responsePromise;

            if (finalResponse && finalResponse.success &&
                finalResponse.data && finalResponse.data.found_elements) {
                // 요소를 찾은 경우
                const tabData = {
                    token: args.token,
                    as_table: args.as_table,
                    access_cookie: args.access_cookie,
                    csrfToken: csrf_token,
                    cookies: cookies,
                    url: similar_tabs[i].url,
                    tab_id: similar_tabs[i].id,
                    tabsLength: similar_tabs.length,
                    type: 2,
                    is_iframe: !finalResponse.data.is_main_frame,  // iframe 여부 설정
                    html: finalResponse.data.html,
                    doc_width: finalResponse.data.doc_width || 0,
                    doc_height: finalResponse.data.doc_height || 0,
                    selected_path: finalResponse.data.selected_path || args.selected_path || '',
                    selected_xywh: finalResponse.data.selected_xywh || args.selected_xywh || {x: 0, y: 0, w: 0, h: 0},
                    client: finalResponse.data.client || {
                        lang: navigator.language,
                        user_agent: navigator.userAgent,
                        referrer: '',
                        viewport_w: 0,
                        viewport_h: 0
                    },
                    dashboard_tab_id: dashboard_tab[0].id,
                    source_tab: false
                };

                data_to_backend.push(tabData);
            } else {
                // 요소를 찾지 못한 경우
                const tabData = {
                    token: args.token,
                    as_table: args.as_table,
                    access_cookie: args.access_cookie,
                    csrfToken: csrf_token,
                    cookies: cookies,
                    url: similar_tabs[i].url,
                    tab_id: similar_tabs[i].id,
                    tabsLength: similar_tabs.length,
                    type: 2,
                    is_iframe: false,
                    html: null, // 데이터 없음 표시
                    dashboard_tab_id: dashboard_tab[0].id,
                    source_tab: false
                };

                data_to_backend.push(tabData);
            }

            // 로딩 상태 업데이트
            let arg_back = {
                tabId: dashboard_tab[0].id,
                readyTabs: data_to_backend.length
            };
            sendToContent(dashboard_tab[0].id, 'newReadyTab', arg_back,
                function(r) { logMessage(r.message); },
                function(r) { logMessage(r); }
            );
        } catch (error) {
            console.error('[BG] getTabsPartData - Error processing tab:', error);

            // 오류 발생 시 기본 데이터 구조 유지
            const errorTabData = {
                token: args.token,
                as_table: args.as_table,
                access_cookie: args.access_cookie,
                csrfToken: csrf_token,
                cookies: cookies,
                url: similar_tabs[i].url,
                tab_id: similar_tabs[i].id,
                tabsLength: similar_tabs.length,
                type: 2,
                is_iframe: false,
                html: null,
                dashboard_tab_id: dashboard_tab[0].id,
                source_tab: false
            };

            data_to_backend.push(errorTabData);
        }
    }

    // 수정 - 끝

    // 폴더 이름 생성
    const folder_name = generateFolderName(main_tab_domain);

    // 서버로 전송할 데이터 준비
    const complete_data = {
        csrfToken: csrf_token,
        token: args.token,
        data: data_to_backend,
        folderName: folder_name
    };
    logMessage('[BG] getTabsPartData - Sending data to backend:',
               {dataCount: data_to_backend.length, folderName: folder_name});

    // 서버로 데이터 전송
    fetch(host + '/ce/tabs/result', {
        method: 'POST',
        headers: {
            'Accept': 'application/json',
            'Content-Type': 'application/json',
            'Authorization': 'Token ' + args.token,
        },
        body: JSON.stringify(complete_data),
        cache: 'no-cache',
        contentType: 'application/json; charset=utf-8',
        processData: false
    })
    .then(function(response) {
        var reader = response.body.getReader();
        var decoder = new TextDecoder();
        let source_taskkey = '';

        function readStream() {
            return reader.read().then(function(result) {
                if (result.done) {
                    logMessage('[BG] getTabsPartData - Processing complete', source_taskkey);

                    // 로딩 탭 닫고 결과 페이지로 이동
                    setTimeout(() => {
                        chrome.tabs.remove(dashboard_tab[0].id);
                        openWebsite(`single?key=${encodeURIComponent(source_taskkey)}`, sendResponse);
                    }, 300);
                    return;
                }

                // 서버 응답 파싱
                var messages = decoder.decode(result.value).trim().split('\n');
                let filteredArray = messages.filter(Boolean);

                if (filteredArray.length > 0) {
                    const lastMessage = filteredArray[filteredArray.length - 1];
                    const jsonStartIndex = lastMessage.indexOf('{');

                    if (jsonStartIndex >= 0) {
                        const json_data = lastMessage.slice(jsonStartIndex, lastMessage.lastIndexOf('}') + 1);
                        try {
                            const parsed_data = JSON.parse(json_data);
                            logMessage('[BG] getTabsPartData - Parsed response data', parsed_data);
                            source_taskkey = parsed_data.sourceTaskkey;
                        } catch (e) {
                            console.error('[BG] getTabsPartData - Error parsing response:', e);
                        }
                    }
                }

                return readStream();
            });
        }

        return readStream();
    })
    .catch(function(error) {
        logMessage('[BG] getTabsPartData - Error:', error);
    });
}
// 수정 - 끝

async function getSimilarTabsCount(sendResponse) {
    try {
        // 현재 활성 탭 가져오기
        let tab_active_option = { active: true, lastFocusedWindow: true };
        let selected_tab = await chrome.tabs.query(tab_active_option);

        if (!selected_tab || selected_tab.length === 0) {
            sendResponse({
                success: false,
                message: "No active tab found",
                data: { count: 0 }
            });
            return;
        }

        // 헬퍼 함수를 사용하여 유사 탭 가져오기
        const { similar_tabs, main_tab_domain, isLocalFile } = await getSimilarTabs(selected_tab[0]);

        logMessage('[BG] getSimilarTabsCount - Found similar tabs:', similar_tabs.length);

        sendResponse({
            success: true,
            message: "Similar tabs count retrieved",
            data: {
                count: similar_tabs.length,
                domain: main_tab_domain,
                isLocalFile: isLocalFile
            }
        });
    } catch (error) {
        console.error('[BG] getSimilarTabsCount - Error:', error);
        sendResponse({
            success: false,
            message: "Error getting similar tabs count: " + error.message,
            data: { count: 0 }
        });
    }
}